#!/usr/bin/env python3
"""Build per-item performance trend charts from published container-lane reports.

Only reports inside the 30-day retention window are read. Each baseline item in
config/perf-baseline.json gets one SVG chart with the measured trend and the
frozen baseline line for both throughput or speed and P99 latency. The script
also writes the manifest consumed by layouts/_shortcodes/perf-trends.html.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORTS_DIR = ROOT / "content" / "reports"
BASELINE_FILE = ROOT / "config" / "perf-baseline.json"
CHART_DIR = ROOT / "static" / "perf-trends"
DATA_FILE = ROOT / "data" / "perf_trends.json"
WINDOW_DAYS = 30
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
REPORT_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})-container-lane\.md$")
TABLE_SEPARATOR_RE = re.compile(r"^\|(?:\s*:?-+:?\s*\|)+$")
FONT = "system-ui, -apple-system, Segoe UI, sans-serif"

SVG_WIDTH = 920
SVG_HEIGHT = 448
PLOT_LEFT = 78.0
PLOT_RIGHT = 890.0
PLOT_WIDTH = PLOT_RIGHT - PLOT_LEFT
PANEL1_TOP = 78.0
PANEL1_HEIGHT = 132.0
PANEL2_TOP = 258.0
PANEL2_HEIGHT = 136.0


class BuildError(Exception):
    pass


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _finite_number(value, label: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise BuildError("%s must be a number" % label)
    number = float(value)
    if not math.isfinite(number):
        raise BuildError("%s must be finite" % label)
    return number


def load_baseline(path: Path = BASELINE_FILE) -> dict:
    try:
        raw = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise BuildError("cannot read baseline: %s" % exc) from exc
    if not isinstance(raw, dict):
        raise BuildError("baseline must be an object")
    collected_at = raw.get("collected_at")
    if not isinstance(collected_at, str) or not DATE_RE.match(collected_at):
        raise BuildError("baseline collected_at must be YYYY-MM-DD")

    specs = (
        ("metadata", "metadata-operations", "Metadata operations",
         "Throughput", "ops/s", "value", "metadata"),
        ("fio", "fio-read-and-write", "FIO read and write",
         "Speed", "GiB/s", "speed_gib_s", "fio"),
    )
    sections = []
    for key, section_id, title, value_label, unit, value_key, field in specs:
        rows = raw.get(field)
        if not isinstance(rows, list) or not rows:
            raise BuildError("baseline %s list is empty" % field)
        items = []
        seen = set()
        for index, row in enumerate(rows):
            if not isinstance(row, dict):
                raise BuildError("baseline %s row %d must be an object" % (field, index))
            item = row.get("item")
            if not isinstance(item, str) or not item:
                raise BuildError("baseline %s row %d needs an item" % (field, index))
            if item in seen:
                raise BuildError("duplicate baseline item: %s" % item)
            seen.add(item)
            value = _finite_number(row.get(value_key), "baseline %s value" % item)
            p99 = _finite_number(row.get("p99_ms"), "baseline %s p99_ms" % item)
            items.append({"item": item, "value": value, "p99_ms": p99})
        sections.append({
            "key": key,
            "id": section_id,
            "title": title,
            "value_label": value_label,
            "unit": unit,
            "items": items,
        })
    return {"collected_at": collected_at, "sections": sections}


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _performance_lines(text: str) -> list[str]:
    lines = text.splitlines()
    start = None
    for index, line in enumerate(lines):
        if line.strip() == "### Performance":
            start = index + 1
            break
    if start is None:
        return []
    for index in range(start, len(lines)):
        if lines[index].startswith("## "):
            return lines[start:index]
    return lines[start:]


def _parse_float(text: str):
    try:
        value = float(text.replace(",", ""))
    except ValueError:
        return None
    return value if math.isfinite(value) else None


def parse_report(text: str) -> dict[tuple[str, str], list[dict]]:
    lines = _performance_lines(text)
    points: dict[tuple[str, str], list[dict]] = {}
    index = 0
    while index < len(lines):
        line = lines[index]
        if not (line.startswith("|") and index + 1 < len(lines)
                and TABLE_SEPARATOR_RE.match(lines[index + 1])):
            index += 1
            continue
        headers = _cells(line)
        rows = []
        cursor = index + 2
        while cursor < len(lines) and lines[cursor].startswith("|"):
            rows.append(_cells(lines[cursor]))
            cursor += 1
        index = cursor
        if not headers or headers[0] != "Item" or "P99 ms" not in headers:
            continue
        p99_index = headers.index("P99 ms")
        if "Speed GiB/s" in headers:
            kind = "fio"
            value_index = headers.index("Speed GiB/s")
        elif "Value" in headers:
            kind = "metadata"
            value_index = headers.index("Value")
        else:
            continue
        for row in rows:
            if len(row) <= max(value_index, p99_index):
                continue
            item = row[0]
            value = _parse_float(row[value_index])
            p99 = _parse_float(row[p99_index])
            if not item or value is None or p99 is None:
                continue
            points.setdefault((kind, item), []).append({
                "value": value,
                "p99_ms": p99,
            })
    return points


def collect_performance(reports_dir: Path, today: dt.date,
                        window_days: int = WINDOW_DAYS) -> tuple[list[str], dict]:
    start = today - dt.timedelta(days=window_days)
    series: dict[tuple[str, str], list[dict]] = {}
    dates: set[str] = set()
    for path in sorted(Path(reports_dir).glob("*-container-lane.md")):
        match = REPORT_RE.match(path.name)
        if not match:
            continue
        try:
            report_date = dt.date.fromisoformat(match.group(1))
        except ValueError:
            continue
        if report_date < start or report_date > today:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:
            raise BuildError("cannot read %s: %s" % (path.name, exc)) from exc
        parsed = parse_report(text)
        if not parsed:
            continue
        date_text = report_date.isoformat()
        dates.add(date_text)
        for key, rows in parsed.items():
            for row in rows:
                series.setdefault(key, []).append({
                    "date": date_text,
                    "value": row["value"],
                    "p99_ms": row["p99_ms"],
                })
    for key in series:
        series[key].sort(key=lambda point: point["date"])
    return sorted(dates), series


def _format_metric(value: float) -> str:
    return f"{value:,.2f}"


def _format_tick(value: float, step: float) -> str:
    if abs(value) < abs(step) * 1e-9:
        value = 0.0
    decimals = 0
    if step < 1:
        decimals = min(3, int(math.ceil(-math.log10(step) - 1e-9)))
    return f"{value:,.{decimals}f}"


def _nice_ticks(values: list[float]) -> tuple[list[float], float]:
    low, high = min(values), max(values)
    if high < low:
        low, high = high, low
    if high == low:
        pad = abs(high) * 0.1 or 1.0
        low -= pad
        high += pad
    span = high - low
    raw = span / 4.0
    magnitude = 10.0 ** math.floor(math.log10(raw))
    residual = raw / magnitude
    if residual <= 1.0:
        step = magnitude
    elif residual <= 2.0:
        step = 2.0 * magnitude
    elif residual <= 5.0:
        step = 5.0 * magnitude
    else:
        step = 10.0 * magnitude
    tick_low = math.floor(low / step) * step
    tick_high = math.ceil(high / step) * step
    if tick_high <= tick_low:
        tick_high = tick_low + step
    count = int(round((tick_high - tick_low) / step))
    ticks = []
    for index in range(count + 1):
        value = tick_low + step * index
        if abs(value) < step * 1e-9:
            value = 0.0
        ticks.append(value)
    return ticks, step


def _value_y(value: float, ticks: list[float], top: float, height: float) -> float:
    low, high = ticks[0], ticks[-1]
    return top + height * (high - value) / (high - low)


def _x_positions(points: list[dict]) -> list[float]:
    if not points:
        return []
    if len(points) == 1:
        return [PLOT_LEFT + PLOT_WIDTH / 2.0]
    ordinals = [dt.date.fromisoformat(point["date"]).toordinal() for point in points]
    low, high = min(ordinals), max(ordinals)
    span = high - low or 1
    return [PLOT_LEFT + (ordinal - low) / span * PLOT_WIDTH for ordinal in ordinals]


def _label_indices(count: int, limit: int = 6) -> list[int]:
    if count <= limit:
        return list(range(count))
    return sorted({int(round(index * (count - 1) / (limit - 1))) for index in range(limit)})


def render_chart(*, item: str, item_id: str, baseline_date: str,
                 value_label: str, unit: str, baseline_value: float,
                 baseline_p99: float, points: list[dict]) -> str:
    def esc(value) -> str:
        return html.escape(str(value), quote=True)

    xs = _x_positions(points)
    dates = [point["date"] for point in points]
    show_year = bool(dates) and dates[0][:4] != dates[-1][:4]
    x_ticks = []
    for index in _label_indices(len(points)):
        label = dt.date.fromisoformat(dates[index]).strftime(
            "%Y-%m-%d" if show_year else "%m-%d")
        x_ticks.append((xs[index], label))

    title_id = "title-" + item_id
    desc_id = "desc-" + item_id
    description = (
        "%s measured over published container-lane reports, compared with the "
        "frozen baseline from %s." % (item, baseline_date))
    chart_title = (
        "%s: baseline %s %s, P99 baseline %s ms"
        % (item, _format_metric(baseline_value), unit, _format_metric(baseline_p99)))

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{SVG_WIDTH}" '
        f'height="{SVG_HEIGHT}" viewBox="0 0 {SVG_WIDTH} {SVG_HEIGHT}" '
        f'role="img" aria-labelledby="{esc(title_id)} {esc(desc_id)}">',
        f'<title id="{esc(title_id)}">{esc(chart_title)}</title>',
        f'<desc id="{esc(desc_id)}">{esc(description)}</desc>',
        f'<rect x="0.5" y="0.5" width="{SVG_WIDTH - 1}" height="{SVG_HEIGHT - 1}" '
        'rx="14" fill="#ffffff" stroke="#dbe2ea"/>',
        f'<text x="24" y="33" font-family="{FONT}" font-size="18" '
        f'font-weight="700" fill="#0f172a">{esc(item)}</text>',
        f'<text x="{SVG_WIDTH - 24}" y="33" text-anchor="end" '
        f'font-family="{FONT}" font-size="11" fill="#64748b">'
        f'Baseline {esc(baseline_date)}</text>',
    ]

    def draw_panel(label: str, top: float, height: float, baseline: float,
                   unit_label: str, values: list[float],
                   empty_note: bool) -> None:
        parts.append(
            f'<text x="{PLOT_LEFT:.0f}" y="{top - 12:.0f}" font-family="{FONT}" '
            f'font-size="12" font-weight="600" fill="#334155">{esc(label)}</text>')
        ticks, step = _nice_ticks(list(values) + [baseline])
        for tick in ticks:
            y = _value_y(tick, ticks, top, height)
            parts.append(
                f'<line x1="{PLOT_LEFT:.1f}" y1="{y:.1f}" x2="{PLOT_RIGHT:.1f}" '
                f'y2="{y:.1f}" stroke="#e5e7eb" stroke-width="1"/>')
            parts.append(
                f'<text x="{PLOT_LEFT - 10:.1f}" y="{y + 4:.1f}" text-anchor="end" '
                f'font-family="{FONT}" font-size="11" fill="#64748b">'
                f'{esc(_format_tick(tick, step))}</text>')
        for x, _ in x_ticks:
            parts.append(
                f'<line x1="{x:.1f}" y1="{top:.1f}" x2="{x:.1f}" '
                f'y2="{top + height:.1f}" stroke="#f1f5f9" stroke-width="1"/>')
        baseline_y = _value_y(baseline, ticks, top, height)
        parts.append(
            f'<line x1="{PLOT_LEFT:.1f}" y1="{baseline_y:.1f}" '
            f'x2="{PLOT_RIGHT:.1f}" y2="{baseline_y:.1f}" stroke="#d97706" '
            'stroke-width="1.6" stroke-dasharray="7 5"/>')
        baseline_label = ("Baseline %s %s" % (_format_metric(baseline), unit_label)).strip()
        label_y = baseline_y - 7 if baseline_y >= top + 18 else baseline_y + 15
        parts.append(
            f'<text x="{PLOT_RIGHT - 4:.1f}" y="{label_y:.1f}" text-anchor="end" '
            f'font-family="{FONT}" font-size="11" font-weight="600" '
            f'fill="#b45309">{esc(baseline_label)}</text>')
        parts.append(
            f'<line x1="{PLOT_LEFT:.1f}" y1="{top + height:.1f}" '
            f'x2="{PLOT_RIGHT:.1f}" y2="{top + height:.1f}" stroke="#94a3b8" '
            'stroke-width="1"/>')
        if points and values:
            coords = [
                (x, _value_y(value, ticks, top, height))
                for x, value in zip(xs, values)
            ]
            if len(coords) > 1:
                bottom = top + height
                area = (
                    f"{coords[0][0]:.1f},{bottom:.1f} "
                    + " ".join(f"{x:.1f},{y:.1f}" for x, y in coords)
                    + f" {coords[-1][0]:.1f},{bottom:.1f}")
                parts.append(
                    f'<polygon points="{area}" fill="#2563eb" fill-opacity="0.07"/>')
                polyline = " ".join(f"{x:.1f},{y:.1f}" for x, y in coords)
                parts.append(
                    f'<polyline points="{polyline}" fill="none" stroke="#2563eb" '
                    'stroke-width="2.2" stroke-linejoin="round" '
                    'stroke-linecap="round"/>')
            for x, y in coords:
                parts.append(
                    f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="#2563eb" '
                    'stroke="#ffffff" stroke-width="1.2"/>')
        elif empty_note:
            parts.append(
                f'<text x="{PLOT_LEFT + PLOT_WIDTH / 2:.1f}" '
                f'y="{top + height / 2:.1f}" text-anchor="middle" '
                f'font-family="{FONT}" font-size="12" fill="#64748b">'
                'No published measurements in this window</text>')

    draw_panel(
        "%s (%s)" % (value_label, unit), PANEL1_TOP, PANEL1_HEIGHT,
        baseline_value, unit, [point["value"] for point in points], True)
    draw_panel(
        "P99 latency (ms)", PANEL2_TOP, PANEL2_HEIGHT,
        baseline_p99, "ms", [point["p99_ms"] for point in points], False)

    axis_bottom = PANEL2_TOP + PANEL2_HEIGHT
    for x, label in x_ticks:
        parts.append(
            f'<line x1="{x:.1f}" y1="{axis_bottom:.1f}" x2="{x:.1f}" '
            f'y2="{axis_bottom + 4:.1f}" stroke="#94a3b8" stroke-width="1"/>')
        parts.append(
            f'<text x="{x:.1f}" y="{axis_bottom + 20:.1f}" text-anchor="middle" '
            f'font-family="{FONT}" font-size="11" fill="#64748b">'
            f'{esc(label)}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def build_charts(baseline: dict, dates: list[str], series: dict,
                 today: dt.date) -> tuple[dict, list[tuple[str, str]]]:
    manifest_sections = []
    charts = []
    for section in baseline["sections"]:
        manifest_items = []
        for row in section["items"]:
            item_id = "%s-%s" % (section["key"], _slug(row["item"]))
            points = series.get((section["key"], row["item"]), [])
            svg = render_chart(
                item=row["item"],
                item_id=item_id,
                baseline_date=baseline["collected_at"],
                value_label=section["value_label"],
                unit=section["unit"],
                baseline_value=row["value"],
                baseline_p99=row["p99_ms"],
                points=points,
            )
            charts.append((item_id, svg))
            manifest_items.append({
                "id": item_id,
                "item": row["item"],
                "baseline": row["value"],
                "baseline_p99_ms": row["p99_ms"],
                "measurements": len(points),
            })
        manifest_sections.append({
            "id": section["id"],
            "title": section["title"],
            "items": manifest_items,
        })
    manifest = {
        "baseline_date": baseline["collected_at"],
        "window_days": WINDOW_DAYS,
        "today": today.isoformat(),
        "start_date": (today - dt.timedelta(days=WINDOW_DAYS)).isoformat(),
        "end_date": today.isoformat(),
        "report_dates": dates,
        "fingerprint": hashlib.sha256(
            "\n".join(svg for _, svg in charts).encode("utf-8")
        ).hexdigest()[:12],
        "sections": manifest_sections,
    }
    return manifest, charts


def write_outputs(manifest: dict, charts: list[tuple[str, str]],
                  chart_dir: Path = CHART_DIR, data_file: Path = DATA_FILE) -> None:
    chart_dir = Path(chart_dir)
    data_file = Path(data_file)
    chart_dir.mkdir(parents=True, exist_ok=True)
    for old in chart_dir.glob("*.svg"):
        old.unlink()
    for item_id, svg in charts:
        (chart_dir / (item_id + ".svg")).write_text(svg, encoding="utf-8")
    data_file.parent.mkdir(parents=True, exist_ok=True)
    data_file.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=True) + "\n",
        encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reports-dir", type=Path, default=REPORTS_DIR)
    parser.add_argument("--baseline", type=Path, default=BASELINE_FILE)
    parser.add_argument("--chart-dir", type=Path, default=CHART_DIR)
    parser.add_argument("--data-file", type=Path, default=DATA_FILE)
    parser.add_argument("--today", help="UTC date YYYY-MM-DD; defaults to today")
    args = parser.parse_args(argv)

    try:
        today = (dt.date.fromisoformat(args.today) if args.today
                 else dt.datetime.now(dt.timezone.utc).date())
        baseline = load_baseline(args.baseline)
        dates, series = collect_performance(args.reports_dir, today)
        manifest, charts = build_charts(baseline, dates, series, today)
        write_outputs(manifest, charts, args.chart_dir, args.data_file)
    except (OSError, ValueError, KeyError, BuildError) as exc:
        print("perf trends: %s" % exc, file=sys.stderr)
        return 2
    print("perf trends: %d charts from %d report(s)" % (len(charts), len(dates)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Validate and install a public report from a repository_dispatch.

The payload is untrusted: it arrives from another repository. Only an exact
front matter, a fixed filename and a results-only English body are accepted.
No HTML, links, paths, IPs, digests, run ids, CJK text or backticks may pass.
The payload channel selects the target directory: release lands in the public
listing, probe lands under content/_probe which Hugo never renders.

Two report kinds are accepted: the single container lane and the full-chain
profile matrix. Each kind owns its slug, title, tags and required sections.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 50000
KEEP_DAYS = 30
# A probe lands under content/_probe, which Hugo never renders, so rollout
# traffic cannot reach the published listing.
CHANNELS = {"release": ROOT / "content" / "reports", "probe": ROOT / "content" / "_probe"}

# Per-kind contract. The performance tables carry a unit slash in two header
# cells (Speed GiB/s), so those exact names are allowed for every kind and the
# remaining headers keep their per-kind bans.
PERF_SLASH_HEADERS = ("Speed GiB/s", "Baseline Speed GiB/s")
SLUGS = {
    "container-lane": {
        "title": '"Curvine container lane daily test report - %s"',
        "link": '"%s container-lane"',
        "tags": {"go": "[container-lane, daily, go]",
                 "no-go": "[container-lane, daily, no-go]"},
        "headings": ("## Quality conclusion", "## Test results", "## Follow-up"),
        "header_banned": ("/", "(", ")"),
        "header_allowed": PERF_SLASH_HEADERS,
    },
    "full-chain": {
        "title": '"Curvine full-chain daily test report - %s"',
        "link": '"%s full-chain"',
        "tags": {"go": "[full-chain, daily, go]",
                 "no-go": "[full-chain, daily, no-go]"},
        "headings": ("## Quality conclusion", "## Test results", "## Follow-up",
                     "## Publication note"),
        "header_banned": ("(", ")"),
        "header_allowed": PERF_SLASH_HEADERS,
    },
}

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
H1_RE = re.compile(r"^# ", re.M)
CJK_RE = re.compile(r"[\u3000-\u303f\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\uff00-\uffef]")
FORBIDDEN = (
    (re.compile(r"(?:^|[\s(\[])/(?:data|var|home|root|tmp|opt|usr|etc|workspace|cvtest|runs|mnt)(?:/|\b)"), "absolute path"),
    (re.compile(r"~[/\\]"), "home path"),
    (re.compile(r"file://", re.I), "file URL"),
    (re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"), "IPv4 address"),
    (re.compile(r"(?<![:A-Za-z0-9])::(?!:)"), "IPv6 address"),
    (re.compile(r"\bsha256:", re.I), "image digest"),
    (re.compile(r"\b[0-9a-f]{40}\b"), "commit hash"),
    (re.compile(r"\b[0-9a-f]{64}\b"), "digest hash"),
    (re.compile(r"\b\d{8}_\d{6}\b"), "run id"),
    (re.compile(r"[a-z][a-z0-9+.-]*://", re.I), "URL"),
    (re.compile(r"<[A-Za-z/!]"), "raw HTML"),
    (re.compile(r"\{\{|\}\}"), "template shortcode"),
    (re.compile(r"!\["), "image"),
    (re.compile(r"\]\("), "link"),
    (re.compile(r"\\\\"), "UNC path"),
)
EXPECTED_KEYS = {"title", "linkTitle", "date", "weight", "tags"}


class Invalid(Exception):
    pass


def _front_matter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise Invalid("missing front matter")
    parts = text.split("---", 2)
    if len(parts) != 3:
        raise Invalid("malformed front matter")
    front: dict[str, str] = {}
    for line in parts[1].splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            raise Invalid("malformed front matter line")
        key, value = line.split(":", 1)
        front[key.strip()] = value.strip()
    if set(front) != EXPECTED_KEYS:
        raise Invalid("unexpected front matter keys")
    return front, parts[2]


def _validate_table(lines: list[str], header_banned: tuple[str, ...],
                    header_allowed: tuple[str, ...] = ()) -> None:
    index = 0
    while index < len(lines):
        line = lines[index]
        if re.match(r"^\| .+\|$", line) and index + 1 < len(lines) and re.match(r"^\|[-: |]+\|$", lines[index + 1]):
            cells = lambda value: value.strip().strip("|").split("|")
            header = cells(line)
            separator = cells(lines[index + 1])
            if len(header) != len(separator):
                raise Invalid("table header/separator width mismatch")
            for name in header:
                if name.strip() in header_allowed:
                    continue
                if any(char in name for char in header_banned):
                    raise Invalid("unsupported character in table header")
            row_index = index + 2
            while row_index < len(lines) and lines[row_index].startswith("|"):
                if len(cells(lines[row_index])) != len(header):
                    raise Invalid("table row width mismatch")
                row_index += 1
            if index > 0 and lines[index - 1].strip():
                raise Invalid("table is not preceded by a blank line")
            if row_index < len(lines) and lines[row_index].strip():
                raise Invalid("table is not followed by a blank line")
            index = row_index
            continue
        index += 1


def validate(content: str, expected_date: str | None = None,
             slug: str = "container-lane") -> str:
    if slug not in SLUGS:
        raise Invalid("unknown report slug")
    spec = SLUGS[slug]
    if not isinstance(content, str):
        raise Invalid("content must be a string")
    size = len(content.encode("utf-8"))
    if size > MAX_BYTES:
        raise Invalid("content is too large")
    front, body = _front_matter(content)
    date = front["date"].strip()
    match = re.match(r"^(\d{4}-\d{2}-\d{2})T00:00:00Z$", date)
    if not match:
        raise Invalid("date must be YYYY-MM-DDT00:00:00Z")
    date = match.group(1)
    if expected_date and date != expected_date:
        raise Invalid("payload date does not match front matter")
    parsed = dt.date.fromisoformat(date)
    today = dt.datetime.now(dt.timezone.utc).date()
    if parsed > today:
        raise Invalid("date is in the future")
    if parsed < today - dt.timedelta(days=KEEP_DAYS):
        raise Invalid("date is older than the 30-day retention window")
    if front["title"] != spec["title"] % date:
        raise Invalid("unexpected title")
    if front["linkTitle"] != spec["link"] % date:
        raise Invalid("unexpected linkTitle")
    if front["weight"] != "-" + date.replace("-", ""):
        raise Invalid("unexpected weight")

    if "`" in content:
        raise Invalid("backticks are not allowed")
    if CJK_RE.search(content):
        raise Invalid("CJK text is not allowed")
    if H1_RE.search(body):
        raise Invalid("body H1 is not allowed")
    if "<" in content:
        raise Invalid("raw HTML is not allowed")
    for pattern, label in FORBIDDEN:
        if pattern.search(content):
            raise Invalid("forbidden %s" % label)
    if body.count("> [!TIP]") + body.count("> [!CAUTION]") != 1:
        raise Invalid("expected exactly one GO/NO-GO alert")
    tags = front["tags"]
    if "> [!TIP]" in body and tags != spec["tags"]["go"]:
        raise Invalid("GO alert and tags disagree")
    if "> [!CAUTION]" in body and tags != spec["tags"]["no-go"]:
        raise Invalid("NO-GO alert and tags disagree")
    for heading in spec["headings"]:
        if heading not in body:
            raise Invalid("missing %s" % heading)
    if not (body.index("## Quality conclusion") < body.index("## Test results")
            < body.index("## Follow-up")):
        raise Invalid("section order is invalid")
    if "## Publication note" in spec["headings"] and (
            body.index("## Follow-up") > body.index("## Publication note")):
        raise Invalid("Publication note must follow Follow-up")
    _validate_table(body.splitlines(), spec["header_banned"],
                   spec.get("header_allowed", ()))
    return date


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--payload", required=True, help="JSON payload file")
    parser.add_argument("--write", action="store_true", help="write the report file")
    parser.add_argument("--withdraw", action="store_true", help="delete the report file")
    args = parser.parse_args(argv)

    try:
        with open(args.payload, "r", encoding="utf-8") as handle:
            payload = json.load(handle)
        if not isinstance(payload, dict):
            raise Invalid("payload must be an object")
        date = payload.get("date")
        slug = payload.get("slug")
        content = payload.get("content")
        channel = payload.get("channel", "release")
        if not isinstance(date, str) or not DATE_RE.match(date):
            raise Invalid("payload date must be YYYY-MM-DD")
        if slug not in SLUGS:
            raise Invalid("payload slug must be one of %s" % ", ".join(sorted(SLUGS)))
        if channel not in CHANNELS:
            raise Invalid("payload channel must be one of %s" % ", ".join(sorted(CHANNELS)))
        directory = CHANNELS[channel]
        target = directory / ("%s-%s.md" % (date, slug))

        if args.withdraw:
            if not target.is_file():
                print("absent")
                return 0
            target.unlink()
            print(target.relative_to(ROOT))
            return 0

        if not isinstance(content, str):
            raise Invalid("payload content must be a string")
        validated = validate(content, date, slug)
        target = directory / ("%s-%s.md" % (validated, slug))
    except (OSError, ValueError, Invalid) as exc:
        print("invalid report: %s" % exc, file=sys.stderr)
        return 2

    if args.write:
        directory.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    print(target.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

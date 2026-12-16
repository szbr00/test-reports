import datetime as dt
import importlib.util
import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location(
    "build_perf_trends", ROOT / "scripts" / "build_perf_trends.py")
trends = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(trends)

BASELINE = ROOT / "config" / "perf-baseline.json"


def sample_report(metadata_rows, fio_rows):
    meta = "\n".join(
        "| %s | %s | ops/s | 1.00 ms | 1.00 | 1.00 | %s | 1.00 | 10 | 0 | - | - | - | - | unknown |"
        % row for row in metadata_rows)
    fio = "\n".join(
        "| %s | %s | 1.00 | 1.00 ms | 1.00 | 1.00 | %s | 1.00 | 10 | 0 | - | - | - | - | unknown |"
        % row for row in fio_rows)
    return """---
title: sample
---

### Performance

#### Metadata operations

| Item | Value | Unit | Avg cost | P50 ms | P95 ms | P99 ms | Max ms | Samples | Errors | Baseline value | Value delta | Baseline P99 ms | P99 delta | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
%s

#### FIO read and write

| Item | Speed GiB/s | IOPS | Avg cost | P50 ms | P95 ms | P99 ms | Max ms | Samples | Errors | Baseline Speed GiB/s | Speed delta | Baseline P99 ms | P99 delta | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
%s

## Failures and attribution
""" % (meta, fio)


class BaselineTest(unittest.TestCase):
    def test_baseline_carries_all_seventeen_items(self):
        baseline = trends.load_baseline(BASELINE)
        self.assertEqual(baseline["collected_at"], "2026-10-05")
        sections = {section["key"]: section for section in baseline["sections"]}
        self.assertEqual(
            [row["item"] for row in sections["metadata"]["items"]],
            ["Create file", "Stat file", "Open file", "Rename file", "Delete file"])
        self.assertEqual(len(sections["fio"]["items"]), 12)
        self.assertEqual(sections["fio"]["items"][0]["item"], "Sequential write 64KB")
        self.assertEqual(sections["fio"]["items"][-1]["item"], "Random read 1MB")

    def test_duplicate_baseline_item_is_rejected(self):
        raw = json.loads(BASELINE.read_text())
        raw["metadata"].append(dict(raw["metadata"][0]))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "baseline.json"
            path.write_text(json.dumps(raw))
            with self.assertRaises(trends.BuildError):
                trends.load_baseline(path)


class ParseReportTest(unittest.TestCase):
    def test_extracts_measured_values_and_ignores_non_numeric(self):
        text = sample_report(
            [("Create file", "1234.5", "4.50"), ("Stat file", "-", "-")],
            [("Sequential write 64KB", "7.25", "3.75")])
        points = trends.parse_report(text)
        self.assertEqual(points[("metadata", "Create file")],
                         [{"value": 1234.5, "p99_ms": 4.5}])
        self.assertNotIn(("metadata", "Stat file"), points)
        self.assertEqual(points[("fio", "Sequential write 64KB")],
                         [{"value": 7.25, "p99_ms": 3.75}])

    def test_report_without_performance_section_has_no_points(self):
        self.assertEqual(trends.parse_report("## Test results\n\nnothing\n"), {})


class BuildTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name)
        self.reports = self.base / "reports"
        self.reports.mkdir()
        self.baseline = trends.load_baseline(BASELINE)

    def tearDown(self):
        self.tmp.cleanup()

    def write_report(self, date, metadata_rows, fio_rows):
        path = self.reports / (date + "-container-lane.md")
        path.write_text(sample_report(metadata_rows, fio_rows), encoding="utf-8")

    def test_collect_filters_to_retention_window_and_renders_every_item(self):
        metadata_rows = [(row["item"], "1000.0", "2.50")
                         for row in self.baseline["sections"][0]["items"]]
        fio_rows = [(row["item"], "5.0", "3.50")
                    for row in self.baseline["sections"][1]["items"]]
        self.write_report("2026-12-14", metadata_rows, fio_rows)
        self.write_report("2026-12-15", metadata_rows, fio_rows)
        self.write_report("2026-11-01", metadata_rows, fio_rows)
        (self.reports / "2026-12-13-container-lane.md").write_text(
            "## Test results\n\nNo performance table.\n", encoding="utf-8")

        dates, series = trends.collect_performance(
            self.reports, dt.date(2026, 12, 15))
        self.assertEqual(dates, ["2026-12-14", "2026-12-15"])
        manifest, charts = trends.build_charts(
            self.baseline, dates, series, dt.date(2026, 12, 15))
        self.assertEqual(len(charts), 17)
        self.assertEqual(len(manifest["sections"][0]["items"]), 5)
        self.assertEqual(len(manifest["sections"][1]["items"]), 12)
        self.assertTrue(all(
            item["measurements"] == 2
            for section in manifest["sections"] for item in section["items"]))

        for item_id, svg in charts:
            root = ET.fromstring(svg)
            self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
            self.assertIn('id="title-' + item_id + '"', svg)
            self.assertIn("stroke-dasharray", svg)
            self.assertIn("#2563eb", svg)
        self.assertIn("Sequential write 64KB", dict(charts)["fio-sequential-write-64kb"])

    def test_item_without_measurements_still_gets_a_baseline_chart(self):
        dates, series = trends.collect_performance(
            self.reports, dt.date(2026, 12, 15))
        manifest, charts = trends.build_charts(
            self.baseline, dates, series, dt.date(2026, 12, 15))
        self.assertEqual(len(charts), 17)
        svg = dict(charts)["metadata-create-file"]
        self.assertIn("No published measurements in this window", svg)
        self.assertIn("Baseline 21,668.74 ops/s", svg)
        self.assertEqual(manifest["report_dates"], [])

    def test_write_outputs_replaces_stale_charts_and_manifest(self):
        self.write_report(
            "2026-12-15",
            [("Create file", "1000.0", "2.50")],
            [("Sequential write 64KB", "5.0", "3.50")])
        dates, series = trends.collect_performance(
            self.reports, dt.date(2026, 12, 15))
        manifest, charts = trends.build_charts(
            self.baseline, dates, series, dt.date(2026, 12, 15))
        chart_dir = self.base / "charts"
        chart_dir.mkdir()
        (chart_dir / "stale.svg").write_text("old")
        data_file = self.base / "data" / "perf_trends.json"
        trends.write_outputs(manifest, charts, chart_dir, data_file)
        svgs = sorted(path.name for path in chart_dir.glob("*.svg"))
        self.assertEqual(len(svgs), 17)
        self.assertNotIn("stale.svg", svgs)
        saved = json.loads(data_file.read_text())
        self.assertEqual(saved["report_dates"], ["2026-12-15"])
        self.assertEqual(saved["baseline_date"], "2026-10-05")
        self.assertRegex(saved["fingerprint"], r"^[0-9a-f]{12}$")

    def test_fingerprint_changes_when_measurements_change(self):
        self.write_report(
            "2026-12-15",
            [("Create file", "1000.0", "2.50")],
            [("Sequential write 64KB", "5.0", "3.50")])
        dates, series = trends.collect_performance(
            self.reports, dt.date(2026, 12, 15))
        first, _ = trends.build_charts(
            self.baseline, dates, series, dt.date(2026, 12, 15))
        self.write_report(
            "2026-12-15",
            [("Create file", "2000.0", "2.50")],
            [("Sequential write 64KB", "5.0", "3.50")])
        dates, series = trends.collect_performance(
            self.reports, dt.date(2026, 12, 15))
        second, _ = trends.build_charts(
            self.baseline, dates, series, dt.date(2026, 12, 15))
        self.assertNotEqual(first["fingerprint"], second["fingerprint"])


if __name__ == "__main__":
    unittest.main()

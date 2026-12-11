---
title: "Curvine container lane daily test report - 2026-12-11"
linkTitle: "2026-12-11 container-lane"
date: 2026-12-11T00:00:00Z
weight: -20261211
tags: [container-lane, daily, go]
---

## Quality conclusion

### Executive summary

> [!TIP]
> Release decision: **GO**. Container lane **PASSED**; ran **1** profiles, **1** passed, **0** failed.

### Quality gates

| Gate | Criterion | Actual | Verdict |
| --- | --- | --- | --- |
| Profiles | Every profile deployed and every suite passed or was classified as known | 1/1 profiles passed, 0 known failures | PASS |
| New regressions | No failures outside the known baseline | 0 new failures | PASS |
| Build | Scoped build produced a usable dist | completed | PASS |
| Resource cleanup | No leftover processes or mounts | 0 processes / 0 mounts | PASS |

### Conclusion

All **1** profiles passed with no failures.

## Test results

### Profile summary

| Profile | Preflight | Result | Duration | Class | Cleanup |
| --- | --- | --- | --- | --- | --- |
| ltp:posix-cv-smoke | PASS | PASS | 20.7s | passed | PASSED |

### Suite summary

| Suite | Result | Total | Passed | Failed | Skipped | Known | New | Duration |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ltp:posix-cv-smoke | PASS | 53 | 53 | 0 | 0 | - | - | 10.2s |

### LTP

- Status: **PASS**
- Suites completed: **1**
- Stats: **53** passed / **0** real failed / **0** skipped / **0** report-consistency errors

| Suite | Status | Passed | Real failed | Skipped | Report errors | Return code |
| --- | --- | --- | --- | --- | --- | --- |
| posix-cv-smoke | PASS | 53 | 0 | 0 | - | - |

## Follow-up

### Defects and fixes

No defects were found in this run.

### Risks

No known risks were recorded.

### Next actions

The nightly lane reruns automatically. Keep the baseline under review.

## Publication note

This public report contains only sanitized test outcomes. Private execution evidence remains internal.

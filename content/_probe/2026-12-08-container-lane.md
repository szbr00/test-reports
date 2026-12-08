---
title: "Curvine container lane daily test report - 2026-12-08"
linkTitle: "2026-12-08 container-lane"
date: 2026-12-08T00:00:00Z
weight: -20261208
tags: [container-lane, daily, go]
---

## Quality conclusion

### Executive summary

> [!TIP]
> Release decision: **GO**. Container lane **PASSED**; no failures were reported.

### Quality gates

| Gate | Criterion | Actual | Verdict |
| --- | --- | --- | --- |
| Container lane | Deploy completed and every suite passed or was classified as known | 2/2 suites passed, 0 skipped, 0 known failures | PASS |
| New regressions | No failures outside the known baseline | 0 new failures | PASS |
| Build | Scoped build produced a usable dist | completed | PASS |
| Resource cleanup | No leftover processes or mounts | 0 processes / 0 mounts | PASS |

### Conclusion

The container lane passed with no failures.

## Test results

### Suite summary

| Suite | Result | Total | Passed | Failed | Skipped | Known | New | Duration |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ltp:posix-cv-smoke | PASS | 53 | 53 | 0 | 0 | - | - | 9.3s |
| nextest:ci-no-ufs | PASS | 4020 | 4009 | 11 | 0 | - | - | 6m11s |

### LTP

- Status: **PASS**
- Cases: **53** passed / **0** failed / **0** skipped

### Deploy

| Phase | Status | Duration |
| --- | --- | --- |
| preflight | PASS | 0.0s |
| artifact | PASS | 0.0s |
| deploy | PASS | 0.1s |
| readiness | PASS | 21.6s |
| teardown | PASS | 0.9s |

## Follow-up

### Defects and fixes

No defects were found in this run.

### Risks

No known risks were recorded.

### Next actions

The nightly lane reruns automatically. Keep the baseline under review.

## Publication note

This public report contains only sanitized test outcomes. Private execution evidence remains internal.

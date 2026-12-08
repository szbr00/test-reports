---
title: "Curvine full-chain daily test report - 2026-12-08"
linkTitle: "2026-12-08 full-chain"
date: 2026-12-08T00:00:00Z
weight: -20261208
tags: [full-chain, daily, go]
---

## Quality conclusion

### Executive summary

> [!TIP]
> Release decision: **GO**. Pipeline **PASS**; ran 7 profiles, 7 passed, 0 failed.

### Quality gates

| Gate | Criterion | Actual | Verdict |
| --- | --- | --- | --- |
| Full-chain result | All required profiles passed | 7/7 profiles passed | PASS |
| Failure attribution | Failures classified into root-cause groups | 0 failures | PASS |
| Resource cleanup | No profile cleanup failed | 7 passed, 0 failed, 0 not recorded | PASS |

### Conclusion

All required profiles passed. Performance differences remain report only.

## Test results

### Profile summary

| Profile | Preflight | Result | Duration | Class | Cleanup |
| --- | --- | --- | --- | --- | --- |
| fast | PASS | PASS | 1.0s | passed | PASS |
| integration | PASS | PASS | 1.0s | passed | PASS |
| daily | PASS | PASS | 1.0s | passed | PASS |
| fuse | PASS | PASS | 1.0s | passed | PASS |
| ltp | PASS | PASS | 1.0s | passed | PASS |
| csi | PASS | PASS | 1.0s | passed | PASS |
| perf-benchmark | PASS | PASS | 1.0s | passed | PASS |

### Performance

> [!NOTE]
> Gate policy: **report only, non-blocking** for the full-chain result. Mark yellow/red vs baseline for human follow-up.

- Status: **passed**
- Gate mode: **report_only**

#### Metadata performance (this run)

| ITEM | VALUE | AVG COST | P50 ms | P95 ms | P99 ms | MAX ms | SAMPLES | ERRORS | Baseline VALUE | VALUE delta | Baseline P99 ms | P99 delta | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Create file | 21000.0 ops/s | 1.9 | 2.0 | 4.0 | 4.0 | 20.0 | 200000 | 0 | 21668.74 | -3.1% | 4.09 | -2.2% | pass |

#### FIO read/write (this run)

| ITEM | SPEED GiB/s | IOPS | AVG COST | P50 ms | P95 ms | P99 ms | MAX ms | SAMPLES | ERRORS | Baseline SPEED GiB/s | SPEED delta | Baseline P99 ms | P99 delta | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sequential write 64KB | 1.7 | 28000.0 | 9.0 | 8.9 | 10.5 | 11.0 | 18.0 | 262144 | 0 | 1.71 | -0.6% | 10.94 | +0.5% | pass |

## Follow-up

### Defects and fixes

No blocking defects were found in this run.

### Risks

Performance remains report only until a frozen baseline is adopted.

### Next actions

| Priority | Role | Action | Done when |
| --- | --- | --- | --- |
| P1 | test-owner | Keep the full-chain matrix running | Next window is green |

## Publication note

This public report contains only sanitized test outcomes. Private execution evidence remains internal.

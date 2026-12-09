---
title: "Curvine full-chain daily test report - 2026-12-09"
linkTitle: "2026-12-09 full-chain"
date: 2026-12-09T00:00:00Z
weight: -20261209
tags: [full-chain, daily, no-go]
---

## Quality conclusion

### Executive summary

> [!CAUTION]
> Release decision: **NO-GO**. Pipeline **FAIL**; ran 7 profiles, 0 passed, 7 failed.

A blocking condition exists. This revision is not releasable.

### Quality gates

| Gate | Criterion | Actual | Verdict |
| --- | --- | --- | --- |
| Full-chain result | All required profiles passed | 0/7 profiles passed | FAIL |
| Failure attribution | Failures classified into root-cause groups | 0 failures | PASS |
| Resource cleanup | No profile cleanup failed | 0 passed, 0 failed, 7 not recorded | PASS |

### Conclusion

Required profiles did not report: fast, integration, daily, fuse, ltp, csi, perf-benchmark.
Route by failure class into product fix, harness fix, or environment work.

## Test results

### Profile summary

| Profile | Preflight | Result | Duration | Class | Cleanup |
| --- | --- | --- | --- | --- | --- |
| fast | NOT_RECORDED | NOT_RUN | - | missing_profile | NOT_RECORDED |
| integration | NOT_RECORDED | NOT_RUN | - | missing_profile | NOT_RECORDED |
| daily | NOT_RECORDED | NOT_RUN | - | missing_profile | NOT_RECORDED |
| fuse | NOT_RECORDED | NOT_RUN | - | missing_profile | NOT_RECORDED |
| ltp | NOT_RECORDED | NOT_RUN | - | missing_profile | NOT_RECORDED |
| csi | NOT_RECORDED | NOT_RUN | - | missing_profile | NOT_RECORDED |
| perf-benchmark | NOT_RECORDED | NOT_RUN | - | missing_profile | NOT_RECORDED |

## Failures and attribution

### Failure analysis

#### fast

- Goal: Complete the profile test scope.
- Expected: All required cases pass.
- Actual: Profile reported not_run.
- Impact: Blocks the full-chain quality gate.
- Class: **missing_profile**
- Failure layer: **test**
- Root-cause confidence: low
- Cleanup: **not_recorded**
- Next step: The profile owner completes attribution.

#### integration

- Goal: Complete the profile test scope.
- Expected: All required cases pass.
- Actual: Profile reported not_run.
- Impact: Blocks the full-chain quality gate.
- Class: **missing_profile**
- Failure layer: **test**
- Root-cause confidence: low
- Cleanup: **not_recorded**
- Next step: The profile owner completes attribution.

#### daily

- Goal: Complete the profile test scope.
- Expected: All required cases pass.
- Actual: Profile reported not_run.
- Impact: Blocks the full-chain quality gate.
- Class: **missing_profile**
- Failure layer: **test**
- Root-cause confidence: low
- Cleanup: **not_recorded**
- Next step: The profile owner completes attribution.

#### fuse

- Goal: Complete the profile test scope.
- Expected: All required cases pass.
- Actual: Profile reported not_run.
- Impact: Blocks the full-chain quality gate.
- Class: **missing_profile**
- Failure layer: **test**
- Root-cause confidence: low
- Cleanup: **not_recorded**
- Next step: The profile owner completes attribution.

#### ltp

- Goal: Complete the profile test scope.
- Expected: All required cases pass.
- Actual: Profile reported not_run.
- Impact: Blocks the full-chain quality gate.
- Class: **missing_profile**
- Failure layer: **test**
- Root-cause confidence: low
- Cleanup: **not_recorded**
- Next step: The profile owner completes attribution.

#### csi

- Goal: Complete the profile test scope.
- Expected: All required cases pass.
- Actual: Profile reported not_run.
- Impact: Blocks the full-chain quality gate.
- Class: **missing_profile**
- Failure layer: **test**
- Root-cause confidence: low
- Cleanup: **not_recorded**
- Next step: The profile owner completes attribution.

#### perf-benchmark

- Goal: Complete the profile test scope.
- Expected: All required cases pass.
- Actual: Profile reported not_run.
- Impact: Blocks the full-chain quality gate.
- Class: **missing_profile**
- Failure layer: **test**
- Root-cause confidence: low
- Cleanup: **not_recorded**
- Next step: The profile owner completes attribution.

### Failed case summary

No individual failed cases were published.

### Failed case reconciliation

| Profile | Reported failures | Source failures | Delta | Notes |
| --- | --- | --- | --- | --- |
| fast | 0 | 0 | +0 | Counts match |
| integration | 0 | 0 | +0 | Counts match |
| daily | 0 | 0 | +0 | Counts match |
| fuse | 0 | 0 | +0 | Counts match |
| ltp | 0 | 0 | +0 | Counts match |
| csi | 0 | 0 | +0 | Counts match |
| perf-benchmark | 0 | 0 | +0 | Counts match |

### Common root-cause groups

Attribution coverage: **0/0 (100.0%)**.

No failed cases.

### All failed cases

No individual failed cases were published.

## Follow-up

### Defects and fixes

Open a defect for each blocking profile or root-cause group, then rerun.

### Risks

A green subset does not override a full-chain NO-GO.
Missing required profiles: fast, integration, daily, fuse, ltp, csi, perf-benchmark.

### Next actions

| Priority | Role | Action | Done when |
| --- | --- | --- | --- |
| P0 | profile-owner | Attribute, fix and rerun the fast profile | Profile passes |
| P0 | profile-owner | Attribute, fix and rerun the integration profile | Profile passes |
| P0 | profile-owner | Attribute, fix and rerun the daily profile | Profile passes |
| P0 | profile-owner | Attribute, fix and rerun the fuse profile | Profile passes |
| P0 | profile-owner | Attribute, fix and rerun the ltp profile | Profile passes |
| P0 | profile-owner | Attribute, fix and rerun the csi profile | Profile passes |
| P0 | profile-owner | Attribute, fix and rerun the perf-benchmark profile | Profile passes |
| P0 | test-owner | Rerun the full chain and update the report | All required profiles pass |

## Publication note

This public report contains only sanitized test outcomes. Private execution evidence remains internal.

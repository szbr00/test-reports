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
> Release decision: **GO**. Container lane **PASSED**; ran **12** profiles, **12** passed, **0** failed.

### Quality gates

| Gate | Criterion | Actual | Verdict |
| --- | --- | --- | --- |
| Profiles | Every profile deployed and every suite passed or was classified as known | 12/12 profiles passed, 7 known failures | PASS |
| New regressions | No failures outside the known baseline | 0 new failures | PASS |
| Build | Scoped build produced a usable dist | completed | PASS |
| Resource cleanup | No leftover processes or mounts | 0 processes / 0 mounts | PASS |
| Failure attribution | Every failed case is assigned to a root-cause group | 7/7 failed case records attributed; 2 root-cause groups | PASS |
| Performance | Report only; the numbers never block a release | 17 measured rows; 0 degraded, 6 below the baseline threshold | PASS |

### Conclusion

All **12** profiles ran without new regressions; **7** known failures remain in the baseline.

## Test results

### Profile summary

| Profile | Preflight | Result | Duration | Class | Cleanup |
| --- | --- | --- | --- | --- | --- |
| curvine-ci:fmt | NOT_RECORDED | PASS | 19.8s | passed | PASSED |
| ltp:posix-cv-smoke | PASS | PASS | 20.6s | passed | PASSED |
| ltp:fs_perms_simple | PASS | PASS | 13.9s | passed | PASSED |
| ltp:fsx | PASS | PASS | 28.4s | passed | PASSED |
| ltp:smoketest | PASS | PASS | 15.3s | passed | PASSED |
| ltp:fs_bind | PASS | PASS | 23.8s | passed | PASSED |
| ltp:io | PASS | PASS | 14.0s | passed | PASSED |
| ltp:fs-jfs | PASS | PASS | 5m13s | passed | PASSED |
| nextest:ci-no-ufs | NOT_RECORDED | PASS | 3m23s | known_failures | PASSED |
| ltp:syscalls-jfs | PASS | PASS | 37m03s | passed | PASSED |
| perf | NOT_RECORDED | PASS | 0.0s | passed | PASSED |
| xfstests:generic | PASS | PASS | 43m21s | passed | PASSED |

### Suite summary

| Suite | Result | Total | Passed | Failed | Skipped | Known | New | Duration |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| curvine-ci:fmt | PASS | 1 | 1 | 0 | 0 | - | - | 2.3s |
| curvine-ci:clippy | PASS | 1 | 1 | 0 | 0 | - | - | 15.1s |
| curvine-ci:clippy-etcd | PASS | 1 | 1 | 0 | 0 | - | - | 2.3s |
| ltp:posix-cv-smoke | PASS | 53 | 53 | 0 | 0 | - | - | 10.1s |
| ltp:fs_perms_simple | PASS | 18 | 18 | 0 | 0 | - | - | 0.4s |
| ltp:fsx | PASS | 1 | 1 | 0 | 0 | - | - | 18.0s |
| ltp:smoketest | PASS | 12 | 9 | 0 | 3 | - | - | 4.9s |
| ltp:fs_bind | PASS | 95 | 95 | 0 | 0 | - | - | 13.4s |
| ltp:io | PASS | 2 | 2 | 0 | 0 | - | - | 0.5s |
| ltp:fs-jfs | PASS | 29 | 26 | 0 | 3 | - | - | 5m05s |
| nextest:ci-no-ufs | PASS | 4225 | 4218 | 7 | 0 | 7 | 0 | 3m23s |
| ltp:syscalls-jfs | PASS | 1252 | 1100 | 0 | 152 | 0 | 0 | 36m50s |
| xfstests:generic | PASS | 162 | 107 | 5 | 50 | - | - | 43m07s |

### LTP

- Status: **PASS**
- Suites completed: **8**
- Stats: **1304** passed / **0** real failed / **158** skipped / **0** report-consistency errors

| Suite | Status | Passed | Real failed | Skipped | Report errors | Return code |
| --- | --- | --- | --- | --- | --- | --- |
| posix-cv-smoke | PASS | 53 | 0 | 0 | 0 | 0 |
| fs_perms_simple | PASS | 18 | 0 | 0 | 0 | 0 |
| fsx | PASS | 1 | 0 | 0 | 0 | 0 |
| smoketest | PASS | 9 | 0 | 3 | 0 | 0 |
| fs_bind | PASS | 95 | 0 | 0 | 0 | 0 |
| io | PASS | 2 | 0 | 0 | 0 | 0 |
| fs-jfs | PASS | 26 | 0 | 3 | 0 | 0 |
| syscalls-jfs | PASS | 1100 | 0 | 152 | 0 | 1 |

### Performance

> [!NOTE]
> Gate policy: **report only, non-blocking** for the container lane result. Rows are marked for human follow-up.

- Status: **PASS**
- Gate mode: **report_only**
- Conditions: threads **16**, small file count **200000**, duration seconds **6651**, mount **fuse**, fs type **curvine**
- Baseline: frozen **2026-10-05**; compare only when conditions match.

#### Metadata operations

| Item | Value | Unit | Avg cost | P50 ms | P95 ms | P99 ms | Max ms | Samples | Errors | Baseline value | Value delta | Baseline P99 ms | P99 delta | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Create file | 1117.07 | ops/s | 14.32 ms | 16.38 | 32.77 | 32.77 | 611.05 | 3200000 | 0 | 21668.74 | -94.8% | 4.09 | +701.1% | fail |
| Stat file | 48278.60 | ops/s | 0.33 ms | 0.51 | 0.51 | 1.02 | 15.24 | 3200000 | 0 | 63487.48 | -24.0% | 2.05 | -50.1% | fail |
| Open file | 17413.78 | ops/s | 0.92 ms | 1.02 | 2.05 | 2.05 | 4.69 | 3200000 | 0 | 63113.20 | -72.4% | 2.05 | -0.1% | fail |
| Rename file | 1567.30 | ops/s | 10.21 ms | 16.38 | 16.38 | 16.38 | 332.55 | 3200000 | 0 | 30314.48 | -94.8% | 4.09 | +300.6% | fail |
| Delete file | 2186.80 | ops/s | 7.31 ms | 8.19 | 8.19 | 16.38 | 148.24 | 3200000 | 0 | 31231.33 | -93.0% | 4.09 | +300.6% | fail |

#### FIO read and write

| Item | Speed GiB/s | IOPS | Avg cost | P50 ms | P95 ms | P99 ms | Max ms | Samples | Errors | Baseline Speed GiB/s | Speed delta | Baseline P99 ms | P99 delta | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sequential write 64KB | 6.80 | 111408.41 | 2.27 ms | 2.18 | 3.36 | 4.23 | 22.99 | 262144 | 0 | 1.71 | +297.7% | 10.94 | -61.4% | pass |
| Sequential read 64KB | 10.93 | 179060.11 | 1.41 ms | 1.16 | 3.42 | 6.52 | 12.87 | 262144 | 0 | 2.28 | +379.3% | 12.78 | -49.0% | pass |
| Random write 64KB | 3.32 | 54420.59 | 4.43 ms | 3.42 | 4.69 | 5.47 | 1416.01 | 262144 | 0 | 1.77 | +87.7% | 10.29 | -46.8% | pass |
| Random read 64KB | 7.18 | 117658.89 | 2.15 ms | 2.09 | 3.23 | 3.92 | 8.55 | 262144 | 0 | 1.12 | +541.2% | 19.53 | -79.9% | pass |
| Sequential write 256KB | 13.32 | 54567.86 | 4.60 ms | 4.36 | 7.24 | 9.24 | 15.96 | 65536 | 0 | 2.73 | +388.0% | 36.44 | -74.6% | pass |
| Sequential read 256KB | 14.59 | 59741.11 | 4.22 ms | 3.69 | 10.55 | 15.27 | 21.11 | 65536 | 0 | 3.11 | +369.0% | 26.08 | -41.4% | pass |
| Random write 256KB | 6.70 | 27443.89 | 8.44 ms | 3.75 | 5.47 | 6.91 | 1422.14 | 65536 | 0 | 2.51 | +166.9% | 30.28 | -77.2% | pass |
| Random read 256KB | 13.76 | 56350.82 | 4.47 ms | 1.83 | 16.58 | 17.69 | 30.57 | 65536 | 0 | 2.37 | +480.5% | 34.34 | -48.5% | pass |
| Sequential write 1MB | 15.49 | 15860.60 | 15.72 ms | 15.40 | 21.10 | 24.51 | 33.18 | 16384 | 0 | 3.45 | +349.0% | 191.89 | -87.2% | pass |
| Sequential read 1MB | 8.35 | 8546.69 | 29.00 ms | 7.05 | 72.88 | 98.04 | 151.75 | 16384 | 0 | 2.72 | +206.9% | 108.53 | -9.7% | pass |
| Random write 1MB | 7.89 | 8082.88 | 27.07 ms | 8.45 | 13.83 | 851.44 | 1414.07 | 16384 | 0 | 3.09 | +155.5% | 229.64 | +270.8% | fail |
| Random read 1MB | 12.17 | 12459.32 | 20.17 ms | 20.32 | 22.94 | 24.77 | 36.06 | 16384 | 0 | 2.15 | +465.9% | 135.27 | -81.7% | pass |

## Failures and attribution

### Failure analysis

#### g-nextest-curvine-proto

- Class: **pre_existing_failure**
- Failure layer: **product**
- Root-cause confidence: **high**
- Root cause: curvine-proto reports 1 failing tests
- Recommendation: rerun curvine-proto and check it against the baseline

#### g-nextest-curvine-server

- Class: **pre_existing_failure**
- Failure layer: **product**
- Root-cause confidence: **high**
- Root cause: curvine-server reports 6 failing tests
- Recommendation: rerun curvine-server and check it against the baseline

### New failures

No new failures.

### Known failures

- curvine-proto::proto_pipeline_test::test_block_write_request_round_trip_with_pipeline_stream
- curvine-server::journal_test::test_apply_snapshot_refuses_empty_over_populated_files
- curvine-server::journal_test::test_journal_replay_consistency_between_leader_and_follower
- curvine-server::journal_test::test_master_restart_with_snapshot_recovery
- curvine-server::journal_test::test_ufs_loader_complete_file_skips_non_mount
- curvine-server::journal_test::test_ufs_loader_mkdir_recreates_missing_ufs_parent
- curvine-server::serving_gate_failover_test::abrupt_failover_during_writes_keeps_inode_ids_unique

### Failed case summary

| Case | Suite | Status | Key error | Root group |
| --- | --- | --- | --- | --- |
| curvine-proto::proto_pipeline_test::test_block_write_request_round_trip_with_pipeline_stream | nextest:ci-no-ufs | FAIL | assertion left right failed | g-nextest-curvine-proto |
| curvine-server::journal_test::test_apply_snapshot_refuses_empty_over_populated_files | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-nextest-curvine-server |
| curvine-server::journal_test::test_journal_replay_consistency_between_leader_and_follower | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-nextest-curvine-server |
| curvine-server::journal_test::test_master_restart_with_snapshot_recovery | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-nextest-curvine-server |
| curvine-server::journal_test::test_ufs_loader_complete_file_skips_non_mount | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-nextest-curvine-server |
| curvine-server::journal_test::test_ufs_loader_mkdir_recreates_missing_ufs_parent | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-nextest-curvine-server |
| curvine-server::serving_gate_failover_test::abrupt_failover_during_writes_keeps_inode_ids_unique | nextest:ci-no-ufs | FAIL | the failover never rejected a write | g-nextest-curvine-server |

### Failed case reconciliation

| Suite | Reported failures | Source failures | Delta |
| --- | --- | --- | --- |
| ltp:posix-cv-smoke | 0 | 0 | 0 |
| ltp:fs_perms_simple | 0 | 0 | 0 |
| ltp:fsx | 0 | 0 | 0 |
| ltp:smoketest | 0 | 0 | 0 |
| ltp:fs_bind | 0 | 0 | 0 |
| ltp:io | 0 | 0 | 0 |
| ltp:fs-jfs | 0 | 0 | 0 |
| nextest:ci-no-ufs | 7 | 7 | 0 |
| ltp:syscalls-jfs | 0 | 0 | 0 |
| xfstests:generic | 5 | - | - |

### Common root-cause groups

#### g-nextest-curvine-proto

- Model class: **pre_existing_failure**; confidence: **high**
- Recommendation: rerun curvine-proto and check it against the baseline

#### g-nextest-curvine-server

- Model class: **pre_existing_failure**; confidence: **high**
- Recommendation: rerun curvine-server and check it against the baseline

## Follow-up

### Defects and fixes

Known failures stay in the baseline until they pass consistently.

### Risks

- 7 nextest cases remain in the known-failure baseline

### Next actions

The nightly lane reruns automatically. Keep the baseline under review.

- rerun curvine-proto and check it against the baseline
- rerun curvine-server and check it against the baseline

## Publication note

This public report contains only sanitized test outcomes. Private execution evidence remains internal.

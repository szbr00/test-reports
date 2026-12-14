---
title: "Curvine container lane daily test report - 2026-12-12"
linkTitle: "2026-12-12 container-lane"
date: 2026-12-12T00:00:00Z
weight: -20261212
tags: [container-lane, daily, no-go]
---

## Quality conclusion

### Executive summary

> [!CAUTION]
> Release decision: **NO-GO**. Container lane **FAILED**; ran **12** profiles, **10** passed, **2** failed. All **13** failures are pre-existing known-baseline failures; no new regressions were found.

### Quality gates

| Gate | Criterion | Actual | Verdict |
| --- | --- | --- | --- |
| Profiles | Every profile deployed and every suite passed | 10/12 profiles passed, 13 known failures | FAIL |
| New regressions | No failures outside the known baseline | 0 new failures | PASS |
| Build | Scoped build produced a usable dist | completed | PASS |
| Resource cleanup | No leftover processes or mounts | 0 processes / 0 mounts | PASS |
| Failure attribution | Every failed case is assigned to a root-cause group | 7/7 failed case records attributed; 2 root-cause groups | PASS |
| Performance | Report only; the numbers never block a release | 17 measured rows; 0 degraded, 0 below the baseline threshold | PASS |

### Conclusion

The release decision is NO-GO because **13** known-baseline failures were reported. They are pre-existing and no new regressions were found. **2** of **12** profiles did not pass. Clear them before the next GO decision.

## Test results

### Profile summary

| Profile | Preflight | Result | Duration | Class | Cleanup |
| --- | --- | --- | --- | --- | --- |
| curvine-ci:fmt | NOT_RECORDED | PASS | 12.9s | passed | PASSED |
| ltp:posix-cv-smoke | PASS | PASS | 20.5s | passed | PASSED |
| ltp:fsx | PASS | PASS | 31.6s | passed | PASSED |
| ltp:fs_perms_simple | PASS | PASS | 10.9s | passed | PASSED |
| ltp:fs_bind | PASS | PASS | 24.1s | passed | PASSED |
| ltp:smoketest | PASS | PASS | 15.5s | passed | PASSED |
| ltp:fs-jfs | PASS | PASS | 5m24s | passed | PASSED |
| ltp:io | PASS | PASS | 11.0s | passed | PASSED |
| nextest:ci-no-ufs | NOT_RECORDED | FAIL | 3m01s | known_failures | PASSED |
| ltp:syscalls-jfs | PASS | PASS | 36m57s | passed | PASSED |
| perf | NOT_RECORDED | PASS | 0.0s | passed | PASSED |
| xfstests:generic | PASS | FAIL | 43m25s | known_failures | PASSED |

### Suite summary

| Suite | Result | Total | Passed | Failed | Skipped | Known | New | Duration |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| curvine-ci:fmt | PASS | 1 | 1 | 0 | 0 | - | - | 2.5s |
| curvine-ci:clippy | PASS | 1 | 1 | 0 | 0 | - | - | 8.3s |
| curvine-ci:clippy-etcd | PASS | 1 | 1 | 0 | 0 | - | - | 2.1s |
| ltp:posix-cv-smoke | PASS | 53 | 53 | 0 | 0 | - | - | 10.1s |
| ltp:fsx | PASS | 1 | 1 | 0 | 0 | - | - | 18.2s |
| ltp:fs_perms_simple | PASS | 18 | 18 | 0 | 0 | - | - | 0.4s |
| ltp:fs_bind | PASS | 95 | 95 | 0 | 0 | - | - | 13.6s |
| ltp:smoketest | PASS | 12 | 9 | 0 | 3 | - | - | 5.0s |
| ltp:fs-jfs | PASS | 29 | 26 | 0 | 3 | - | - | 5m10s |
| ltp:io | PASS | 2 | 2 | 0 | 0 | - | - | 0.5s |
| nextest:ci-no-ufs | FAIL | 4225 | 4218 | 7 | 0 | 7 | 0 | 3m01s |
| ltp:syscalls-jfs | PASS | 1252 | 1100 | 0 | 152 | 0 | 0 | 36m46s |
| xfstests:generic | FAIL | 162 | 106 | 6 | 50 | 6 | 0 | 43m12s |

### LTP

- Status: **PASS**
- Suites completed: **8**
- Stats: **1304** passed / **0** real failed / **158** skipped / **0** report-consistency errors

| Suite | Status | Passed | Real failed | Skipped | Report errors | Return code |
| --- | --- | --- | --- | --- | --- | --- |
| posix-cv-smoke | PASS | 53 | 0 | 0 | 0 | 0 |
| fsx | PASS | 1 | 0 | 0 | 0 | 0 |
| fs_perms_simple | PASS | 18 | 0 | 0 | 0 | 0 |
| fs_bind | PASS | 95 | 0 | 0 | 0 | 0 |
| smoketest | PASS | 9 | 0 | 3 | 0 | 0 |
| fs-jfs | PASS | 26 | 0 | 3 | 0 | 0 |
| io | PASS | 2 | 0 | 0 | 0 | 0 |
| syscalls-jfs | PASS | 1100 | 0 | 152 | 0 | 1 |

### Performance

> [!NOTE]
> Gate policy: **report only, non-blocking** for the container lane result. Rows are marked for human follow-up.

- Status: **PASS**
- Gate mode: **report_only**
- Conditions: threads **16**, small file count **200000**, duration seconds **6659**, mount **fuse**, fs type **curvine**
- Baseline: none frozen yet; rows carry no verdict.

#### Metadata operations

| Item | Value | Unit | Avg cost | P50 ms | P95 ms | P99 ms | Max ms | Samples | Errors | Baseline value | Value delta | Baseline P99 ms | P99 delta | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Create file | 1110.25 | ops/s | 14.41 ms | 16.38 | 32.77 | 32.77 | 612.68 | 3200000 | 0 | - | - | - | - | unknown |
| Stat file | 47729.42 | ops/s | 0.33 ms | 0.51 | 0.51 | 1.02 | 3.45 | 3200000 | 0 | - | - | - | - | unknown |
| Open file | 17216.67 | ops/s | 0.93 ms | 1.02 | 2.05 | 2.05 | 19.47 | 3200000 | 0 | - | - | - | - | unknown |
| Rename file | 1573.45 | ops/s | 10.17 ms | 16.38 | 16.38 | 16.38 | 324.23 | 3200000 | 0 | - | - | - | - | unknown |
| Delete file | 2192.54 | ops/s | 7.30 ms | 8.19 | 8.19 | 16.38 | 138.44 | 3200000 | 0 | - | - | - | - | unknown |

#### FIO read and write

| Item | Speed GiB/s | IOPS | Avg cost | P50 ms | P95 ms | P99 ms | Max ms | Samples | Errors | Baseline Speed GiB/s | Speed delta | Baseline P99 ms | P99 delta | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sequential write 64KB | 6.98 | 114373.47 | 2.21 ms | 2.11 | 3.26 | 4.11 | 18.56 | 262144 | 0 | - | - | - | - | unknown |
| Sequential read 64KB | 11.00 | 180291.61 | 1.39 ms | 1.16 | 3.23 | 6.65 | 12.52 | 262144 | 0 | - | - | - | - | unknown |
| Random write 64KB | 3.50 | 57286.71 | 4.21 ms | 3.16 | 4.29 | 5.01 | 1376.36 | 262144 | 0 | - | - | - | - | unknown |
| Random read 64KB | 7.45 | 122097.81 | 2.07 ms | 1.99 | 3.23 | 4.36 | 9.89 | 262144 | 0 | - | - | - | - | unknown |
| Sequential write 256KB | 13.69 | 56061.59 | 4.31 ms | 3.98 | 7.24 | 9.37 | 22.14 | 65536 | 0 | - | - | - | - | unknown |
| Sequential read 256KB | 15.14 | 62001.89 | 4.04 ms | 3.03 | 12.78 | 17.43 | 26.33 | 65536 | 0 | - | - | - | - | unknown |
| Random write 256KB | 6.72 | 27524.57 | 8.19 ms | 3.72 | 5.93 | 8.45 | 1382.06 | 65536 | 0 | - | - | - | - | unknown |
| Random read 256KB | 14.10 | 57740.97 | 4.35 ms | 0.63 | 16.91 | 17.96 | 31.55 | 65536 | 0 | - | - | - | - | unknown |
| Sequential write 1MB | 15.33 | 15693.49 | 15.75 ms | 15.40 | 21.63 | 25.03 | 31.37 | 16384 | 0 | - | - | - | - | unknown |
| Sequential read 1MB | 9.26 | 9486.97 | 25.91 ms | 1.00 | 70.78 | 88.60 | 178.62 | 16384 | 0 | - | - | - | - | unknown |
| Random write 1MB | 7.59 | 7772.30 | 28.52 ms | 10.55 | 17.69 | 834.67 | 1427.69 | 16384 | 0 | - | - | - | - | unknown |
| Random read 1MB | 12.24 | 12535.58 | 20.05 ms | 20.05 | 22.94 | 24.77 | 44.45 | 16384 | 0 | - | - | - | - | unknown |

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
- generic/035
- generic/089
- generic/451
- generic/504
- generic/707
- generic/795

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
| ltp:fsx | 0 | 0 | 0 |
| ltp:fs_perms_simple | 0 | 0 | 0 |
| ltp:fs_bind | 0 | 0 | 0 |
| ltp:smoketest | 0 | 0 | 0 |
| ltp:fs-jfs | 0 | 0 | 0 |
| ltp:io | 0 | 0 | 0 |
| nextest:ci-no-ufs | 7 | 7 | 0 |
| ltp:syscalls-jfs | 0 | 0 | 0 |
| xfstests:generic | 6 | - | - |

### Common root-cause groups

#### g-nextest-curvine-proto

- Model class: **pre_existing_failure**; confidence: **high**
- Recommendation: rerun curvine-proto and check it against the baseline

#### g-nextest-curvine-server

- Model class: **pre_existing_failure**; confidence: **high**
- Recommendation: rerun curvine-server and check it against the baseline

## Follow-up

### Defects and fixes

No new defects: the failures are pre-existing known-baseline failures. Clear them before the next GO decision, then rerun the lane.

### Risks

- 7 nextest cases remain in the known-failure baseline

### Next actions

Fix the failures and rerun the lane; do not publish a GO decision.

- rerun curvine-proto and check it against the baseline
- rerun curvine-server and check it against the baseline

## Publication note

This public report contains only sanitized test outcomes. Private execution evidence remains internal.

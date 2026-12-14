---
title: "Curvine container lane daily test report - 2026-12-13"
linkTitle: "2026-12-13 container-lane"
date: 2026-12-13T00:00:00Z
weight: -20261213
tags: [container-lane, daily, no-go]
---

## Quality conclusion

### Executive summary

> [!CAUTION]
> Release decision: **NO-GO**. Container lane **FAILED**; ran **12** profiles in **5** modules, **3** of **5** modules passed. All **12** failures are pre-existing known-baseline failures; no new regressions were found.

### Quality gates

| Gate | Criterion | Actual | Verdict |
| --- | --- | --- | --- |
| Modules | Every module and every suite passed | 3/5 modules passed | FAIL |
| Failures | No failed cases, known or new | 12 failed: 0 new, 12 known | FAIL |
| Build | Scoped build produced a usable dist | completed | PASS |
| Resource cleanup | No leftover processes or mounts | 0 processes / 0 mounts | PASS |
| Failure attribution | Every failed case record is assigned to a root-cause group | 12/12 failed case records attributed; 7 root-cause groups | PASS |
| Performance | Report only; the numbers never block a release | 17 measured rows; 0 degraded, 0 below the baseline threshold | PASS |

### Conclusion

The release decision is NO-GO because **12** known-baseline failures were reported. They are pre-existing and no new regressions were found. **2** of **5** modules did not pass. Clear them before the next GO decision.

## Test results

### Module summary

| Module | Profiles | Preflight | Result | Duration | Class | Cleanup |
| --- | --- | --- | --- | --- | --- | --- |
| curvine-ci | 1 | NOT_RECORDED | PASS | 4m56s | passed | PASSED |
| LTP | 8 | PASS | PASS | 44m27s | passed | PASSED |
| nextest | 1 | NOT_RECORDED | FAIL | 6m59s | known_failures | PASSED |
| Performance | 1 | NOT_RECORDED | PASS | 0.0s | passed | PASSED |
| xfstests | 1 | PASS | FAIL | 43m20s | known_failures | PASSED |

### Suite summary

| Suite | Result | Total | Passed | Failed | Skipped | Known | New | Duration |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| curvine-ci:fmt | PASS | 1 | 1 | 0 | 0 | - | - | 2.4s |
| curvine-ci:clippy | PASS | 1 | 1 | 0 | 0 | - | - | 4m45s |
| curvine-ci:clippy-etcd | PASS | 1 | 1 | 0 | 0 | - | - | 8.7s |
| ltp:posix-cv-smoke | PASS | 53 | 53 | 0 | 0 | - | - | 10.1s |
| ltp:fs_perms_simple | PASS | 18 | 18 | 0 | 0 | - | - | 0.4s |
| ltp:fsx | PASS | 1 | 1 | 0 | 0 | - | - | 18.4s |
| ltp:fs_bind | PASS | 95 | 95 | 0 | 0 | - | - | 13.7s |
| ltp:smoketest | PASS | 12 | 9 | 0 | 3 | - | - | 5.0s |
| ltp:fs-jfs | PASS | 29 | 26 | 0 | 3 | - | - | 5m11s |
| ltp:io | PASS | 2 | 2 | 0 | 0 | - | - | 0.5s |
| nextest:ci-no-ufs | FAIL | 4229 | 4222 | 7 | 0 | 7 | 0 | 6m59s |
| ltp:syscalls-jfs | PASS | 1252 | 1100 | 0 | 152 | 0 | 0 | 36m52s |
| xfstests:generic | FAIL | 162 | 107 | 5 | 50 | 5 | 0 | 43m07s |

### LTP

- Status: **PASS**
- Suites completed: **8**
- Stats: **1304** passed / **0** real failed / **158** skipped / **0** report-consistency errors

| Suite | Status | Passed | Real failed | Skipped | Report errors | Return code |
| --- | --- | --- | --- | --- | --- | --- |
| posix-cv-smoke | PASS | 53 | 0 | 0 | 0 | 0 |
| fs_perms_simple | PASS | 18 | 0 | 0 | 0 | 0 |
| fsx | PASS | 1 | 0 | 0 | 0 | 0 |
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
- Conditions: threads **16**, small file count **200000**, duration seconds **6655**, mount **fuse**, fs type **curvine**
- Baseline: frozen **2026-12-13**; compare only when conditions match.

#### Metadata operations

| Item | Value | Unit | Avg cost | P50 ms | P95 ms | P99 ms | Max ms | Samples | Errors | Baseline value | Value delta | Baseline P99 ms | P99 delta | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Create file | 1111.37 | ops/s | 14.40 ms | 16.38 | 32.77 | 32.77 | 615.34 | 3200000 | 0 | 1111.37 | +0.0% | 32.77 | +0.0% | pass |
| Stat file | 47469.87 | ops/s | 0.34 ms | 0.51 | 0.51 | 1.02 | 3.80 | 3200000 | 0 | 47729.42 | -0.5% | 1.02 | +0.0% | pass |
| Open file | 16810.12 | ops/s | 0.95 ms | 1.02 | 2.05 | 2.05 | 5.15 | 3200000 | 0 | 17216.67 | -2.4% | 2.05 | +0.0% | pass |
| Rename file | 1575.54 | ops/s | 10.15 ms | 16.38 | 16.38 | 16.38 | 316.52 | 3200000 | 0 | 1573.45 | +0.1% | 16.38 | +0.0% | pass |
| Delete file | 2196.53 | ops/s | 7.28 ms | 8.19 | 8.19 | 16.38 | 131.62 | 3200000 | 0 | 2192.54 | +0.2% | 16.38 | +0.0% | pass |

#### FIO read and write

| Item | Speed GiB/s | IOPS | Avg cost | P50 ms | P95 ms | P99 ms | Max ms | Samples | Errors | Baseline Speed GiB/s | Speed delta | Baseline P99 ms | P99 delta | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sequential write 64KB | 6.86 | 112411.66 | 2.24 ms | 2.15 | 3.29 | 4.18 | 20.98 | 262144 | 0 | 6.86 | -0.0% | 4.18 | +0.0% | pass |
| Sequential read 64KB | 10.91 | 178693.93 | 1.41 ms | 1.20 | 3.26 | 5.80 | 12.05 | 262144 | 0 | 10.93 | -0.2% | 6.52 | -11.1% | pass |
| Random write 64KB | 3.32 | 54454.51 | 4.48 ms | 3.36 | 4.55 | 5.34 | 1436.88 | 262144 | 0 | 3.32 | +0.0% | 5.34 | -0.0% | pass |
| Random read 64KB | 7.25 | 118778.43 | 2.13 ms | 2.07 | 3.23 | 3.95 | 8.80 | 262144 | 0 | 7.25 | -0.0% | 3.95 | +0.0% | pass |
| Sequential write 256KB | 14.06 | 57588.75 | 4.35 ms | 4.05 | 6.91 | 9.24 | 33.24 | 65536 | 0 | 13.69 | +2.7% | 9.24 | -0.0% | pass |
| Sequential read 256KB | 15.07 | 61709.98 | 4.09 ms | 3.59 | 10.68 | 16.45 | 24.16 | 65536 | 0 | 15.07 | +0.0% | 16.45 | +0.0% | pass |
| Random write 256KB | 6.73 | 27570.89 | 8.10 ms | 3.88 | 5.28 | 7.11 | 1344.32 | 65536 | 0 | 6.72 | +0.2% | 7.11 | -0.0% | pass |
| Random read 256KB | 14.72 | 60290.71 | 4.15 ms | 2.34 | 14.75 | 16.91 | 29.63 | 65536 | 0 | 14.10 | +4.4% | 17.69 | -4.4% | pass |
| Sequential write 1MB | 15.58 | 15953.26 | 15.67 ms | 15.27 | 21.10 | 24.25 | 36.41 | 16384 | 0 | 15.49 | +0.6% | 24.51 | -1.1% | pass |
| Sequential read 1MB | 10.89 | 11153.17 | 22.03 ms | 0.93 | 73.92 | 79.17 | 167.51 | 16384 | 0 | 9.26 | +17.6% | 88.60 | -10.7% | pass |
| Random write 1MB | 8.08 | 8278.93 | 26.05 ms | 7.77 | 14.48 | 817.89 | 1366.02 | 16384 | 0 | 7.89 | +2.4% | 834.67 | -2.0% | pass |
| Random read 1MB | 12.27 | 12564.42 | 20.06 ms | 20.05 | 22.94 | 26.61 | 42.12 | 16384 | 0 | 12.24 | +0.2% | 24.77 | +7.4% | pass |

## Failures and attribution

### Failure analysis

#### g-journal-leader-election

- Class: **pre_existing_failure**
- Failure layer: **harness**
- Root-cause confidence: **medium**
- Root cause: journal tests race master election and assert pre-serving-gate behavior
- Recommendation: merge the committed stale-test fix and delete the skip entries
- Issue: **needs_human**

#### g-proto-pipeline-roundtrip

- Class: **pre_existing_failure**
- Failure layer: **harness**
- Root-cause confidence: **low**
- Root cause: pipeline round trip still asserts the pre-serving-gate contract
- Recommendation: merge the committed proto test fix once upstream accepts it
- Issue: **needs_human**

#### g-serving-gate-failover

- Class: **pre_existing_failure**
- Failure layer: **harness**
- Root-cause confidence: **low**
- Root cause: abrupt failover keeps a client session heartbeat warning
- Recommendation: merge the committed failover test fix and rerun the case
- Issue: **needs_human**

#### g-xfstests-dir-nlink

- Class: **pre_existing_failure**
- Failure layer: **product**
- Root-cause confidence: **medium**
- Root cause: directory nlink is 1 but xfstests expects 0 after rename overwrite
- Recommendation: fix directory nlink semantics, then drop the baseline entry
- Issue: **needs_human**

#### g-xfstests-posix-lock

- Class: **pre_existing_failure**
- Failure layer: **product**
- Root-cause confidence: **medium**
- Root cause: path-keyed locks: unlinked fcntl returns ENOENT, flock absent from proc locks
- Recommendation: fix path-keyed lock state, then drop the baseline entries
- Issue: **needs_human**

#### g-xfstests-read-cache

- Class: **pre_existing_failure**
- Failure layer: **product**
- Root-cause confidence: **medium**
- Root cause: buffered read racing an O_DIRECT write returns stale page-cache data
- Recommendation: fix read cache coherence, then drop the baseline entry
- Issue: **needs_human**

#### g-xfstests-write-path

- Class: **pre_existing_failure**
- Failure layer: **product**
- Root-cause confidence: **medium**
- Root cause: rm and cp under drop_caches surface cp EEXIST and cmp data mismatch
- Recommendation: fix the write path, then drop the baseline entry
- Issue: **needs_human**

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
- generic/795

### Failed case summary

| Case | Suite | Status | Key error | Root group |
| --- | --- | --- | --- | --- |
| curvine-proto::proto_pipeline_test::test_block_write_request_round_trip_with_pipeline_stream | nextest:ci-no-ufs | FAIL | assertion left right failed | g-proto-pipeline-roundtrip |
| curvine-server::journal_test::test_apply_snapshot_refuses_empty_over_populated_files | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-journal-leader-election |
| curvine-server::journal_test::test_journal_replay_consistency_between_leader_and_follower | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-journal-leader-election |
| curvine-server::journal_test::test_master_restart_with_snapshot_recovery | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-journal-leader-election |
| curvine-server::journal_test::test_ufs_loader_complete_file_skips_non_mount | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-journal-leader-election |
| curvine-server::journal_test::test_ufs_loader_mkdir_recreates_missing_ufs_parent | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-journal-leader-election |
| curvine-server::serving_gate_failover_test::abrupt_failover_during_writes_keeps_inode_ids_unique | nextest:ci-no-ufs | FAIL | the failover never rejected a write | g-serving-gate-failover |
| generic/035 | xfstests:generic | FAIL | nlink is 1, should be 0 | g-xfstests-dir-nlink |
| generic/089 | xfstests:generic | FAIL | can t lock lock file t_mtab : No such file or directory | g-xfstests-posix-lock |
| generic/451 | xfstests:generic | FAIL | get stale data from buffer read | g-xfstests-read-cache |
| generic/504 | xfstests:generic | FAIL | lock info not found | g-xfstests-posix-lock |
| generic/795 | xfstests:generic | FAIL | output mismatch | g-xfstests-write-path |

### Failed case reconciliation

| Suite | Reported failures | Source failures | Delta |
| --- | --- | --- | --- |
| ltp:posix-cv-smoke | 0 | 0 | 0 |
| ltp:fs_perms_simple | 0 | 0 | 0 |
| ltp:fsx | 0 | 0 | 0 |
| ltp:fs_bind | 0 | 0 | 0 |
| ltp:smoketest | 0 | 0 | 0 |
| ltp:fs-jfs | 0 | 0 | 0 |
| ltp:io | 0 | 0 | 0 |
| nextest:ci-no-ufs | 7 | 7 | 0 |
| ltp:syscalls-jfs | 0 | 0 | 0 |
| xfstests:generic | 5 | 5 | 0 |

### Common root-cause groups

#### g-journal-leader-election

- Model class: **pre_existing_failure**; confidence: **medium**
- Recommendation: merge the committed stale-test fix and delete the skip entries

#### g-proto-pipeline-roundtrip

- Model class: **pre_existing_failure**; confidence: **low**
- Recommendation: merge the committed proto test fix once upstream accepts it

#### g-serving-gate-failover

- Model class: **pre_existing_failure**; confidence: **low**
- Recommendation: merge the committed failover test fix and rerun the case

#### g-xfstests-dir-nlink

- Model class: **pre_existing_failure**; confidence: **medium**
- Recommendation: fix directory nlink semantics, then drop the baseline entry

#### g-xfstests-posix-lock

- Model class: **pre_existing_failure**; confidence: **medium**
- Recommendation: fix path-keyed lock state, then drop the baseline entries

#### g-xfstests-read-cache

- Model class: **pre_existing_failure**; confidence: **medium**
- Recommendation: fix read cache coherence, then drop the baseline entry

#### g-xfstests-write-path

- Model class: **pre_existing_failure**; confidence: **medium**
- Recommendation: fix the write path, then drop the baseline entry

## Follow-up

### Defects and fixes

No new defects: the failures are pre-existing known-baseline failures. Clear them before the next GO decision, then rerun the lane.

- Related issue: **needs_human**

### Risks

- **12** known failures remain in the nightly baseline; they are pre-existing, not new regressions.

### Next actions

Fix the failures and rerun the lane; do not publish a GO decision.

- merge the committed stale-test fix and delete the skip entries
- merge the committed proto test fix once upstream accepts it
- merge the committed failover test fix and rerun the case
- fix directory nlink semantics, then drop the baseline entry
- fix path-keyed lock state, then drop the baseline entries
- fix read cache coherence, then drop the baseline entry
- fix the write path, then drop the baseline entry

## Publication note

This public report contains only sanitized test outcomes. Private execution evidence remains internal.

---
title: "Curvine container lane daily test report - 2026-12-15"
linkTitle: "2026-12-15 container-lane"
date: 2026-12-15T00:00:00Z
weight: -20261215
tags: [container-lane, daily, no-go]
---

## Quality conclusion

### Executive summary

> [!CAUTION]
> Release decision: **NO-GO**. Container lane **FAILED**; ran **12** profiles in **5** modules, **3** of **5** modules passed.

### Quality gates

| Gate | Criterion | Actual | Verdict |
| --- | --- | --- | --- |
| Modules | Every module and every suite passed | 3/5 modules passed | FAIL |
| Failures | No failed cases, known or new | 11 failed: 5 new, 6 known | FAIL |
| Build | Scoped build produced a usable dist | completed | PASS |
| Resource cleanup | No leftover processes or mounts | 0 processes / 0 mounts | PASS |
| Failure attribution | Every failed case record is assigned to a root-cause group | 11/11 failed case records attributed; 7 root-cause groups | PASS |
| Performance | Report only; the numbers never block a release | 17 measured rows; 3 degraded, 10 below the baseline threshold | PASS |

### Conclusion

The lane failed in the **tests** phase. Review the failed phase before the next release decision.

## Test results

### Module summary

| Module | Profiles | Preflight | Result | Duration | Class | Cleanup |
| --- | --- | --- | --- | --- | --- | --- |
| curvine-ci | 1 | NOT_RECORDED | PASS | 37.6s | passed | PASSED |
| LTP | 8 | PASS | PASS | 55m11s | passed | PASSED |
| nextest | 1 | NOT_RECORDED | FAIL | 3m48s | failed | PASSED |
| Performance | 1 | NOT_RECORDED | PASS | 2m29s | passed | PASSED |
| xfstests | 1 | PASS | FAIL | 1h26m | known_failures | PASSED |

### Suite summary

| Suite | Result | Total | Passed | Failed | Skipped | Known | New | Duration |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| curvine-ci:fmt | PASS | 1 | 1 | 0 | 0 | - | - | 2.4s |
| curvine-ci:clippy | PASS | 1 | 1 | 0 | 0 | - | - | 28.8s |
| curvine-ci:clippy-etcd | PASS | 1 | 1 | 0 | 0 | - | - | 6.5s |
| ltp:posix-cv-smoke | PASS | 53 | 53 | 0 | 0 | - | - | 14.3s |
| ltp:fs_perms_simple | PASS | 18 | 18 | 0 | 0 | - | - | 0.5s |
| ltp:fsx | PASS | 1 | 1 | 0 | 0 | - | - | 29.6s |
| ltp:smoketest | PASS | 12 | 9 | 0 | 3 | - | - | 16.0s |
| ltp:fs_bind | PASS | 95 | 95 | 0 | 0 | - | - | 16.0s |
| ltp:fs-jfs | PASS | 29 | 26 | 0 | 3 | - | - | 6m19s |
| ltp:io | PASS | 2 | 2 | 0 | 0 | - | - | 0.6s |
| nextest:ci-no-ufs | FAIL | 4308 | 4302 | 6 | 0 | 1 | 5 | 3m48s |
| ltp:syscalls-jfs | PASS | 1252 | 1100 | 0 | 152 | 0 | 0 | 47m29s |
| xfstests:generic | FAIL | 162 | 107 | 5 | 50 | 5 | 0 | 1h26m |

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
| fs-jfs | PASS | 26 | 0 | 3 | 0 | 0 |
| io | PASS | 2 | 0 | 0 | 0 | 0 |
| syscalls-jfs | PASS | 1100 | 0 | 152 | 0 | 1 |

### Performance

> [!NOTE]
> Gate policy: **report only, non-blocking** for the container lane result. Rows are marked for human follow-up.

- Status: **PASS**
- Gate mode: **report_only**
- Conditions: threads **40**, small file count **5000**, duration seconds **146**, mount **client_fuse**, fs type **curvine**
- Baseline: frozen **2026-10-05**; compare only when conditions match.

#### Metadata operations

| Item | Value | Unit | Avg cost | P50 ms | P95 ms | P99 ms | Max ms | Samples | Errors | Baseline value | Value delta | Baseline P99 ms | P99 delta | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Create file | 12969.26 | ops/s | 3.08 ms | 4.09 | 4.09 | 6.37 | 6.37 | 200000 | 0 | 21668.74 | -40.1% | 4.09 | +55.8% | fail |
| Stat file | 114049.79 | ops/s | 0.35 ms | 0.51 | 0.51 | 0.51 | 2.27 | 200000 | 0 | 63487.48 | +79.6% | 2.05 | -75.1% | pass |
| Open file | 111793.49 | ops/s | 0.36 ms | 0.51 | 0.51 | 0.51 | 0.60 | 200000 | 0 | 63113.20 | +77.1% | 2.05 | -75.1% | pass |
| Rename file | 24977.42 | ops/s | 1.60 ms | 2.05 | 2.05 | 4.09 | 4.19 | 200000 | 0 | 30314.48 | -17.6% | 4.09 | +0.1% | degraded |
| Delete file | 28182.39 | ops/s | 1.38 ms | 2.05 | 2.05 | 2.05 | 179.22 | 200000 | 0 | 31231.33 | -9.8% | 4.09 | -50.0% | pass |

#### FIO read and write

| Item | Speed GiB/s | IOPS | Avg cost | P50 ms | P95 ms | P99 ms | Max ms | Samples | Errors | Baseline Speed GiB/s | Speed delta | Baseline P99 ms | P99 delta | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sequential write 64KB | 1.76 | 28765.94 | 8.63 ms | 8.85 | 10.94 | 13.04 | 30.45 | 262144 | 0 | 1.71 | +2.7% | 10.94 | +19.2% | degraded |
| Sequential read 64KB | 1.60 | 26138.60 | 8.97 ms | 9.24 | 13.43 | 15.53 | 21.95 | 262144 | 0 | 2.28 | -30.0% | 12.78 | +21.5% | fail |
| Random write 64KB | 1.74 | 28512.51 | 8.60 ms | 8.36 | 9.37 | 10.29 | 404.11 | 262144 | 0 | 1.77 | -1.7% | 10.29 | -0.0% | pass |
| Random read 64KB | 0.95 | 15532.62 | 15.36 ms | 15.66 | 19.01 | 19.79 | 26.57 | 262144 | 0 | 1.12 | -15.4% | 19.53 | +1.3% | degraded |
| Sequential write 256KB | 2.09 | 8564.56 | 26.00 ms | 23.72 | 60.03 | 73.92 | 121.19 | 65536 | 0 | 2.73 | -23.4% | 36.44 | +102.9% | fail |
| Sequential read 256KB | 2.47 | 10119.83 | 21.62 ms | 21.36 | 32.64 | 35.39 | 57.51 | 65536 | 0 | 3.11 | -20.6% | 26.08 | +35.7% | fail |
| Random write 256KB | 1.99 | 8147.19 | 29.23 ms | 28.44 | 37.49 | 43.25 | 511.19 | 65536 | 0 | 2.51 | -20.8% | 30.28 | +42.8% | fail |
| Random read 256KB | 1.84 | 7522.50 | 31.41 ms | 32.11 | 38.54 | 41.16 | 61.85 | 65536 | 0 | 2.37 | -22.5% | 34.34 | +19.9% | fail |
| Sequential write 1MB | 2.41 | 2468.59 | 93.15 ms | 85.46 | 200.28 | 295.70 | 636.28 | 16384 | 0 | 3.45 | -30.1% | 191.89 | +54.1% | fail |
| Sequential read 1MB | 2.06 | 2113.25 | 106.12 ms | 122.16 | 160.43 | 181.40 | 211.14 | 16384 | 0 | 2.72 | -24.1% | 108.53 | +67.1% | fail |
| Random write 1MB | 2.25 | 2301.45 | 103.09 ms | 102.24 | 139.46 | 263.19 | 556.74 | 16384 | 0 | 3.09 | -27.3% | 229.64 | +14.6% | fail |
| Random read 1MB | 1.63 | 1671.67 | 144.13 ms | 147.85 | 168.82 | 175.11 | 222.11 | 16384 | 0 | 2.15 | -24.1% | 135.27 | +29.5% | fail |

## Failures and attribution

### Failure analysis

#### g-journal-leader-election

- Class: **harness_failure**
- Failure layer: **harness**
- Root-cause confidence: **medium**
- Root cause: journal tests mutate while the master is not yet serving after promotion
- Recommendation: wait for the serving gate in the test setup and rerun the file
- Issue: **needs_human**

#### g-serving-gate-durability

- Class: **pre_existing_failure**
- Failure layer: **product**
- Root-cause confidence: **high**
- Root cause: Acked journaled write is lost when the leader dies before flush
- Recommendation: land the upstream durability fix and keep the baseline entry
- Issue: **2953**

#### g-xfstests-nlink

- Class: **pre_existing_failure**
- Failure layer: **product**
- Root-cause confidence: **high**
- Root cause: FUSE getattr reports nlink 1 on directories after rename overwrite
- Recommendation: track product fix and retire the baseline entry
- Issue: **needs_human**

#### g-xfstests-lock-unlinked

- Class: **pre_existing_failure**
- Failure layer: **product**
- Root-cause confidence: **high**
- Root cause: FUSE returns ENOENT for fcntl lock on an unlinked path
- Recommendation: track product fix and retire the baseline entry
- Issue: **needs_human**

#### g-xfstests-stale-buffer-read

- Class: **pre_existing_failure**
- Failure layer: **product**
- Root-cause confidence: **high**
- Root cause: Buffered read racing async O_DIRECT write returns stale data
- Recommendation: track product cache fix and retire the baseline entry
- Issue: **needs_human**

#### g-xfstests-flock-owner

- Class: **pre_existing_failure**
- Failure layer: **product**
- Root-cause confidence: **high**
- Root cause: flock on Curvine file leaves no owner record in proc locks
- Recommendation: track product lock fix and retire the baseline entry
- Issue: **needs_human**

#### g-xfstests-rm-cp-cache

- Class: **pre_existing_failure**
- Failure layer: **product**
- Root-cause confidence: **high**
- Root cause: Repeated rm and cp under drop_caches yields EEXIST and data diffs
- Recommendation: track product cache fix and retire the baseline entry
- Issue: **needs_human**

### New failures

- curvine-server::journal_test::test_apply_snapshot_refuses_empty_over_populated_files
- curvine-server::journal_test::test_journal_replay_consistency_between_leader_and_follower
- curvine-server::journal_test::test_master_restart_with_snapshot_recovery
- curvine-server::journal_test::test_ufs_loader_complete_file_skips_non_mount
- curvine-server::journal_test::test_ufs_loader_mkdir_recreates_missing_ufs_parent

### Known failures

- curvine-server::serving_gate_failover_test::abrupt_failover_during_writes_keeps_inode_ids_unique
- generic/035
- generic/089
- generic/451
- generic/504
- generic/795

### Attribution

Phase: **tests**. Reason: **test_failures**.

### Failed case summary

| Case | Suite | Status | Key error | Root group |
| --- | --- | --- | --- | --- |
| curvine-server::journal_test::test_apply_snapshot_refuses_empty_over_populated_files | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-journal-leader-election |
| curvine-server::journal_test::test_journal_replay_consistency_between_leader_and_follower | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-journal-leader-election |
| curvine-server::journal_test::test_master_restart_with_snapshot_recovery | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-journal-leader-election |
| curvine-server::journal_test::test_ufs_loader_complete_file_skips_non_mount | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-journal-leader-election |
| curvine-server::journal_test::test_ufs_loader_mkdir_recreates_missing_ufs_parent | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-journal-leader-election |
| curvine-server::serving_gate_failover_test::abrupt_failover_during_writes_keeps_inode_ids_unique | nextest:ci-no-ufs | FAIL | - | g-serving-gate-durability |
| generic/035 | xfstests:generic | FAIL | nlink is 1, should be 0 | g-xfstests-nlink |
| generic/089 | xfstests:generic | FAIL | can t lock lock file t_mtab : No such file or directory | g-xfstests-lock-unlinked |
| generic/451 | xfstests:generic | FAIL | get stale data from buffer read | g-xfstests-stale-buffer-read |
| generic/504 | xfstests:generic | FAIL | lock info not found | g-xfstests-flock-owner |
| generic/795 | xfstests:generic | FAIL | SCRATCH_MNT/orig0 SCRATCH_MNT/fsv0 differ: char 1, line 1 | g-xfstests-rm-cp-cache |

### Failed case reconciliation

| Suite | Reported failures | Source failures | Delta |
| --- | --- | --- | --- |
| ltp:posix-cv-smoke | 0 | 0 | 0 |
| ltp:fs_perms_simple | 0 | 0 | 0 |
| ltp:fsx | 0 | 0 | 0 |
| ltp:smoketest | 0 | 0 | 0 |
| ltp:fs_bind | 0 | 0 | 0 |
| ltp:fs-jfs | 0 | 0 | 0 |
| ltp:io | 0 | 0 | 0 |
| nextest:ci-no-ufs | 6 | 6 | 0 |
| ltp:syscalls-jfs | 0 | 0 | 0 |
| xfstests:generic | 5 | 5 | 0 |

### Common root-cause groups

#### g-journal-leader-election

- Model class: **harness_failure**; confidence: **medium**
- Recommendation: wait for the serving gate in the test setup and rerun the file

#### g-serving-gate-durability

- Model class: **pre_existing_failure**; confidence: **high**
- Recommendation: land the upstream durability fix and keep the baseline entry

#### g-xfstests-nlink

- Model class: **pre_existing_failure**; confidence: **high**
- Recommendation: track product fix and retire the baseline entry

#### g-xfstests-lock-unlinked

- Model class: **pre_existing_failure**; confidence: **high**
- Recommendation: track product fix and retire the baseline entry

#### g-xfstests-stale-buffer-read

- Model class: **pre_existing_failure**; confidence: **high**
- Recommendation: track product cache fix and retire the baseline entry

#### g-xfstests-flock-owner

- Model class: **pre_existing_failure**; confidence: **high**
- Recommendation: track product lock fix and retire the baseline entry

#### g-xfstests-rm-cp-cache

- Model class: **pre_existing_failure**; confidence: **high**
- Recommendation: track product cache fix and retire the baseline entry

## Follow-up

### Defects and fixes

Open a product defect for each new failure case, then rerun the lane.

- Related issue: **needs_human**
- Related issue: **2953**

### Risks

- **6** known failures remain in the nightly baseline; they are pre-existing, not new regressions.
- 5 nextest failures are not in the known-failure baseline
- xfstests:generic has 5 accepted baseline failures

### Next actions

Fix the failures and rerun the lane; do not publish a GO decision.

- wait for the serving gate in the test setup and rerun the file
- land the upstream durability fix and keep the baseline entry
- track product fix and retire the baseline entry
- track product cache fix and retire the baseline entry
- track product lock fix and retire the baseline entry

## Publication note

This public report contains only sanitized test outcomes. Private execution evidence remains internal.

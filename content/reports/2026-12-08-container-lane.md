---
title: "Curvine container lane daily test report - 2026-12-08"
linkTitle: "2026-12-08 container-lane"
date: 2026-12-08T00:00:00Z
weight: -20261208
tags: [container-lane, daily, no-go]
---

## Quality conclusion

### Executive summary

> [!CAUTION]
> Release decision: **NO-GO**. Container lane **FAILED**; ran **8** profiles, **7** passed, **1** failed.

### Quality gates

| Gate | Criterion | Actual | Verdict |
| --- | --- | --- | --- |
| Profiles | Every profile deployed and every suite passed or was classified as known | 7/8 profiles passed, 9 known failures | FAIL |
| New regressions | No failures outside the known baseline | 0 new failures | FAIL |
| Build | Scoped build produced a usable dist | completed | PASS |
| Resource cleanup | No leftover processes or mounts | 0 processes / 0 mounts | PASS |
| Failure attribution | Every failed case is assigned to a root-cause group | 14/14 failed case records attributed; 4 root-cause groups | PASS |

### Conclusion

**1** of **8** profiles did not pass. Resolve them before the next release decision.

## Test results

### Profile summary

| Profile | Preflight | Result | Duration | Class | Cleanup |
| --- | --- | --- | --- | --- | --- |
| ltp:posix-cv-smoke | PASS | PASS | 20m40s | known_failures | PASSED |
| ltp:fs_perms_simple | PASS | PASS | 10.8s | passed | PASSED |
| ltp:fsx | PASS | PASS | 28.6s | passed | PASSED |
| ltp:fs_bind | PASS | PASS | 24.9s | passed | PASSED |
| ltp:smoketest | PASS | PASS | 15.5s | passed | PASSED |
| ltp:io | PASS | PASS | 10.8s | passed | PASSED |
| ltp:fs-jfs | PASS | PASS | 10m20s | passed | PASSED |
| ltp:syscalls-jfs | PASS | FAIL | 20m37s | failed | PASSED |

### Suite summary

| Suite | Result | Total | Passed | Failed | Skipped | Known | New | Duration |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ltp:posix-cv-smoke | PASS | 53 | 53 | 0 | 0 | - | - | 9.5s |
| nextest:ci-no-ufs | PASS | 4020 | 4011 | 9 | 0 | 9 | 0 | 20m17s |
| ltp:fs_perms_simple | PASS | 18 | 18 | 0 | 0 | - | - | 0.4s |
| ltp:fsx | PASS | 1 | 1 | 0 | 0 | - | - | 15.1s |
| ltp:fs_bind | PASS | 95 | 95 | 0 | 0 | - | - | 11.5s |
| ltp:smoketest | PASS | 12 | 9 | 0 | 3 | - | - | 2.0s |
| ltp:io | PASS | 2 | 2 | 0 | 0 | - | - | 0.4s |
| ltp:fs-jfs | PASS | 29 | 26 | 0 | 3 | - | - | 10m10s |
| ltp:syscalls-jfs | FAIL | 1252 | 1147 | 5 | 100 | - | - | 20m27s |

### LTP

- Status: **FAIL**
- Suites completed: **8**
- Suites remaining: **0**
- Stats: **1351** passed / **5** real failed / **106** skipped / **0** report-consistency errors

| Suite | Status | Passed | Real failed | Skipped | Report errors | Return code |
| --- | --- | --- | --- | --- | --- | --- |
| posix-cv-smoke | PASS | 53 | 0 | 0 | 0 | 0 |
| fs_perms_simple | PASS | 18 | 0 | 0 | 0 | 0 |
| fsx | PASS | 1 | 0 | 0 | 0 | 0 |
| fs_bind | PASS | 95 | 0 | 0 | 0 | 0 |
| smoketest | PASS | 9 | 0 | 3 | 0 | 0 |
| io | PASS | 2 | 0 | 0 | 0 | 0 |
| fs-jfs | PASS | 26 | 0 | 3 | 0 | 0 |
| syscalls-jfs | FAIL | 1147 | 5 | 100 | 0 | 1 |

## Failures and attribution

### Failure analysis

#### g-nextest-curvine-proto

- Class: **pre_existing_failure**
- Failure layer: **product**
- Root-cause confidence: **high**
- Root cause: curvine-proto reports 1 failing tests
- Recommendation: rerun curvine-proto and check it against the baseline

#### g-nextest-curvine-raft

- Class: **pre_existing_failure**
- Failure layer: **product**
- Root-cause confidence: **high**
- Root cause: curvine-raft reports 2 failing tests
- Recommendation: rerun curvine-raft and check it against the baseline

#### g-nextest-curvine-server

- Class: **pre_existing_failure**
- Failure layer: **product**
- Root-cause confidence: **high**
- Root cause: curvine-server reports 6 failing tests
- Recommendation: rerun curvine-server and check it against the baseline

#### g-ltp-syscalls-jfs

- Class: **unknown_failure**
- Failure layer: **product**
- Root-cause confidence: **low**
- Root cause: ltp:syscalls-jfs reports 5 failing cases
- Recommendation: rerun the suite and inspect the failing cases in its run log

### New failures

- ioctl_pidfd05
- ioctl_pidfd06
- landlock08
- recvmsg02
- setxattr03

### Known failures

- curvine-proto::proto_pipeline_test::test_block_write_request_round_trip_with_pipeline_stream
- curvine-raft::lib::raft::raft_node::raft_node_recovery_tests::a_restarting_candidate_anchors_the_snapshot_marker_at_the_restored_state
- curvine-raft::lib::raft::raft_node::raft_node_recovery_tests::leader_step_down_reinstalls_the_local_snapshot_and_reanchors_the_markers
- curvine-server::journal_test::test_apply_snapshot_refuses_empty_over_populated_files
- curvine-server::journal_test::test_journal_replay_consistency_between_leader_and_follower
- curvine-server::journal_test::test_master_restart_with_snapshot_recovery
- curvine-server::journal_test::test_ufs_loader_complete_file_skips_non_mount
- curvine-server::journal_test::test_ufs_loader_mkdir_recreates_missing_ufs_parent
- curvine-server::serving_gate_failover_test::abrupt_failover_during_writes_keeps_inode_ids_unique

### Attribution

Phase: **suite**. Reason: **suite_failed**.

### Failed case summary

| Case | Suite | Status | Key error | Root group |
| --- | --- | --- | --- | --- |
| curvine-proto::proto_pipeline_test::test_block_write_request_round_trip_with_pipeline_stream | nextest:ci-no-ufs | FAIL | assertion left right failed | g-nextest-curvine-proto |
| curvine-raft::lib::raft::raft_node::raft_node_recovery_tests::a_restarting_candidate_anchors_the_snapshot_marker_at_the_restored_state | nextest:ci-no-ufs | FAIL | assertion left right failed | g-nextest-curvine-raft |
| curvine-raft::lib::raft::raft_node::raft_node_recovery_tests::leader_step_down_reinstalls_the_local_snapshot_and_reanchors_the_markers | nextest:ci-no-ufs | FAIL | assertion left right failed: the local snapshot reinstall must re-anchor | g-nextest-curvine-raft |
| curvine-server::journal_test::test_apply_snapshot_refuses_empty_over_populated_files | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-nextest-curvine-server |
| curvine-server::journal_test::test_journal_replay_consistency_between_leader_and_follower | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-nextest-curvine-server |
| curvine-server::journal_test::test_master_restart_with_snapshot_recovery | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-nextest-curvine-server |
| curvine-server::journal_test::test_ufs_loader_complete_file_skips_non_mount | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-nextest-curvine-server |
| curvine-server::journal_test::test_ufs_loader_mkdir_recreates_missing_ufs_parent | nextest:ci-no-ufs | FAIL | Error: NotLeaderMaster | g-nextest-curvine-server |
| curvine-server::serving_gate_failover_test::abrupt_failover_during_writes_keeps_inode_ids_unique | nextest:ci-no-ufs | FAIL | the failover never rejected a write | g-nextest-curvine-server |
| ioctl_pidfd05 | ltp:syscalls-jfs | FAIL | : TINFO: Overall timeout per run is 0h 02m 00s | g-ltp-syscalls-jfs |
| ioctl_pidfd06 | ltp:syscalls-jfs | FAIL | : TINFO: Overall timeout per run is 0h 02m 00s | g-ltp-syscalls-jfs |
| landlock08 | ltp:syscalls-jfs | FAIL | : TINFO: Overall timeout per run is 0h 02m 00s | g-ltp-syscalls-jfs |
| recvmsg02 | ltp:syscalls-jfs | FAIL | : TINFO: Overall timeout per run is 0h 02m 00s | g-ltp-syscalls-jfs |
| setxattr03 | ltp:syscalls-jfs | FAIL | : TINFO: Overall timeout per run is 0h 02m 00s | g-ltp-syscalls-jfs |

### Failed case reconciliation

| Suite | Reported failures | Source failures | Delta |
| --- | --- | --- | --- |
| ltp:posix-cv-smoke | 0 | 0 | 0 |
| nextest:ci-no-ufs | 9 | 9 | 0 |
| ltp:fs_perms_simple | 0 | 0 | 0 |
| ltp:fsx | 0 | 0 | 0 |
| ltp:fs_bind | 0 | 0 | 0 |
| ltp:smoketest | 0 | 0 | 0 |
| ltp:io | 0 | 0 | 0 |
| ltp:fs-jfs | 0 | 0 | 0 |
| ltp:syscalls-jfs | 5 | 5 | 0 |

### Common root-cause groups

#### g-nextest-curvine-proto

- Model class: **pre_existing_failure**; confidence: **high**
- Recommendation: rerun curvine-proto and check it against the baseline

#### g-nextest-curvine-raft

- Model class: **pre_existing_failure**; confidence: **high**
- Recommendation: rerun curvine-raft and check it against the baseline

#### g-nextest-curvine-server

- Model class: **pre_existing_failure**; confidence: **high**
- Recommendation: rerun curvine-server and check it against the baseline

#### g-ltp-syscalls-jfs

- Model class: **unknown_failure**; confidence: **low**
- Recommendation: rerun the suite and inspect the failing cases in its run log

## Follow-up

### Defects and fixes

Attribute the failed phase, fix the cause, then rerun the lane.

### Risks

- 9 nextest cases remain in the known-failure baseline
- ltp:syscalls-jfs still has 5 failing cases in this environment

### Next actions

Fix the failures and rerun the lane; do not publish a GO decision.

- rerun curvine-proto and check it against the baseline
- rerun curvine-raft and check it against the baseline
- rerun curvine-server and check it against the baseline
- rerun the suite and inspect the failing cases in its run log

## Publication note

This public report contains only sanitized test outcomes. Private execution evidence remains internal.

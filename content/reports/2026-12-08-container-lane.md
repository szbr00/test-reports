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
> Release decision: **GO**. Container lane **PASSED** with **11** known failures; no new regressions.

### Quality gates

| Gate | Criterion | Actual | Verdict |
| --- | --- | --- | --- |
| Container lane | Deploy completed and every suite passed or was classified as known | 1/2 suites passed, 0 skipped, 11 known failures | PASS |
| New regressions | No failures outside the known baseline | 0 new failures | PASS |
| Build | Scoped build produced a usable dist | completed | PASS |
| Resource cleanup | No leftover processes or mounts | 0 processes / 0 mounts | PASS |

### Conclusion

The container lane passed. No new regressions were found; **11** known failures remain in the baseline.

## Test results

### Suite summary

| Suite | Result | Total | Passed | Failed | Skipped | Known | New | Duration |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ltp:posix-cv-smoke | PASS | 53 | 53 | 0 | 0 | - | - | 9.3s |
| nextest:ci-no-ufs | FAIL | 4020 | 4009 | 11 | 0 | 11 | 0 | 6m11s |

### LTP

- Status: **PASS**
- Cases: **53** passed / **0** failed / **0** skipped
- Return code: **0**

### Deploy

| Phase | Status | Duration |
| --- | --- | --- |
| preflight | PASS | 0.0s |
| artifact | PASS | 0.0s |
| deploy | PASS | 0.1s |
| readiness | PASS | 21.6s |
| teardown | PASS | 0.9s |

## Failures and attribution

### New failures

No new failures.

### Known failures

- curvine-proto::proto_pipeline_test::test_block_write_request_round_trip_with_pipeline_stream
- curvine-raft::lib::raft::raft_node::raft_node_recovery_tests::a_restarting_candidate_anchors_the_snapshot_marker_at_the_restored_state
- curvine-raft::lib::raft::raft_node::raft_node_recovery_tests::leader_step_down_reinstalls_the_local_snapshot_and_reanchors_the_markers
- curvine-server::journal_test::test_apply_snapshot_refuses_empty_over_populated_files
- curvine-server::journal_test::test_journal_replay_consistency_between_leader_and_follower
- curvine-server::journal_test::test_master_restart_with_snapshot_recovery
- curvine-server::journal_test::test_ufs_loader_complete_file_skips_non_mount
- curvine-server::journal_test::test_ufs_loader_mkdir_recreates_missing_ufs_parent
- curvine-server::journal_test::test_coalesced_add_block_replays_identically_on_follower
- curvine-server::journal_test::test_raft_consensus_and_state_synchronization_between_two_masters
- curvine-server::serving_gate_failover_test::abrupt_failover_during_writes_keeps_inode_ids_unique

### Attribution

Source-test failures are classified against the known baseline.

## Follow-up

### Defects and fixes

Known failures stay in the baseline until they pass consistently.

### Risks

**11** known failures remain in the nightly baseline.

### Next actions

The nightly lane reruns automatically. Keep the baseline under review.

## Publication note

This public report contains only sanitized test outcomes. Private execution evidence remains internal.

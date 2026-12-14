---
title: "Curvine container lane daily test report - 2026-12-14"
linkTitle: "2026-12-14 container-lane"
date: 2026-12-14T00:00:00Z
weight: -20261214
tags: [container-lane, daily, no-go]
---

## Quality conclusion

### Executive summary

> [!CAUTION]
> Release decision: **NO-GO**. Container lane **FAILED**; ran **12** profiles in **5** modules, **4** of **5** modules passed. All **6** failures are pre-existing known-baseline failures; no new regressions were found.

### Quality gates

| Gate | Criterion | Actual | Verdict |
| --- | --- | --- | --- |
| Modules | Every module and every suite passed | 4/5 modules passed | FAIL |
| Failures | No failed cases, known or new | 6 failed: 0 new, 6 known | FAIL |
| Build | Scoped build produced a usable dist | completed | PASS |
| Resource cleanup | No leftover processes or mounts | 0 processes / 0 mounts | PASS |
| Failure attribution | Every failed case record is assigned to a root-cause group | 6/6 failed case records attributed; 6 root-cause groups | PASS |
| Performance | Report only; the numbers never block a release | 17 measured rows; 0 degraded, 0 below the baseline threshold | PASS |

### Conclusion

The release decision is NO-GO because **6** known-baseline failures were reported. They are pre-existing and no new regressions were found. **1** of **5** modules did not pass. Clear them before the next GO decision.

## Test results

### Module summary

| Module | Profiles | Preflight | Result | Duration | Class | Cleanup |
| --- | --- | --- | --- | --- | --- | --- |
| curvine-ci | 1 | NOT_RECORDED | PASS | 44.0s | passed | PASSED |
| LTP | 8 | PASS | PASS | 44m07s | passed | PASSED |
| nextest | 1 | NOT_RECORDED | PASS | 3m51s | passed | PASSED |
| Performance | 1 | NOT_RECORDED | PASS | 0.0s | passed | PASSED |
| xfstests | 1 | PASS | FAIL | 43m35s | known_failures | PASSED |

### Suite summary

| Suite | Result | Total | Passed | Failed | Skipped | Known | New | Duration |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| curvine-ci:fmt | PASS | 1 | 1 | 0 | 0 | - | - | 2.4s |
| curvine-ci:clippy | PASS | 1 | 1 | 0 | 0 | - | - | 32.7s |
| curvine-ci:clippy-etcd | PASS | 1 | 1 | 0 | 0 | - | - | 8.9s |
| ltp:posix-cv-smoke | PASS | 53 | 53 | 0 | 0 | - | - | 10.1s |
| ltp:fsx | PASS | 1 | 1 | 0 | 0 | - | - | 18.4s |
| ltp:fs_perms_simple | PASS | 18 | 18 | 0 | 0 | - | - | 0.4s |
| ltp:smoketest | PASS | 12 | 9 | 0 | 3 | - | - | 5.0s |
| ltp:fs_bind | PASS | 95 | 95 | 0 | 0 | - | - | 13.5s |
| ltp:io | PASS | 2 | 2 | 0 | 0 | - | - | 0.5s |
| ltp:fs-jfs | PASS | 29 | 26 | 0 | 3 | - | - | 5m04s |
| nextest:ci-no-ufs | PASS | 4299 | 4299 | 0 | 0 | 0 | 0 | 3m51s |
| ltp:syscalls-jfs | PASS | 1252 | 1100 | 0 | 152 | 0 | 0 | 36m46s |
| xfstests:generic | FAIL | 162 | 106 | 6 | 50 | 6 | 0 | 43m22s |

### LTP

- Status: **PASS**
- Suites completed: **8**
- Stats: **1304** passed / **0** real failed / **158** skipped / **0** report-consistency errors

| Suite | Status | Passed | Real failed | Skipped | Report errors | Return code |
| --- | --- | --- | --- | --- | --- | --- |
| posix-cv-smoke | PASS | 53 | 0 | 0 | 0 | 0 |
| fsx | PASS | 1 | 0 | 0 | 0 | 0 |
| fs_perms_simple | PASS | 18 | 0 | 0 | 0 | 0 |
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
- Conditions: threads **16**, small file count **200000**, duration seconds **6610**, mount **fuse**, fs type **curvine**
- Baseline: frozen **2026-12-13**; compare only when conditions match.

#### Metadata operations

| Item | Value | Unit | Avg cost | P50 ms | P95 ms | P99 ms | Max ms | Samples | Errors | Baseline value | Value delta | Baseline P99 ms | P99 delta | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Create file | 1116.82 | ops/s | 14.32 ms | 16.38 | 32.77 | 32.77 | 614.32 | 3200000 | 0 | 1111.37 | +0.5% | 32.77 | +0.0% | pass |
| Stat file | 49072.20 | ops/s | 0.32 ms | 0.51 | 0.51 | 1.02 | 4.07 | 3200000 | 0 | 47729.42 | +2.8% | 1.02 | +0.0% | pass |
| Open file | 18032.13 | ops/s | 0.89 ms | 1.02 | 2.05 | 2.05 | 4.57 | 3200000 | 0 | 17216.67 | +4.7% | 2.05 | +0.0% | pass |
| Rename file | 1579.93 | ops/s | 10.13 ms | 16.38 | 16.38 | 16.38 | 337.69 | 3200000 | 0 | 1573.45 | +0.4% | 16.38 | +0.0% | pass |
| Delete file | 2213.15 | ops/s | 7.23 ms | 8.19 | 8.19 | 16.38 | 156.68 | 3200000 | 0 | 2192.54 | +0.9% | 16.38 | +0.0% | pass |

#### FIO read and write

| Item | Speed GiB/s | IOPS | Avg cost | P50 ms | P95 ms | P99 ms | Max ms | Samples | Errors | Baseline Speed GiB/s | Speed delta | Baseline P99 ms | P99 delta | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sequential write 64KB | 7.00 | 114623.52 | 2.20 ms | 2.11 | 3.19 | 3.98 | 22.28 | 262144 | 0 | 6.86 | +2.0% | 4.18 | -4.7% | pass |
| Sequential read 64KB | 11.10 | 181791.96 | 1.38 ms | 1.12 | 3.62 | 6.46 | 11.32 | 262144 | 0 | 10.93 | +1.5% | 6.52 | -1.0% | pass |
| Random write 64KB | 3.40 | 55751.60 | 4.33 ms | 3.23 | 4.42 | 5.14 | 1403.71 | 262144 | 0 | 3.32 | +2.4% | 5.34 | -3.7% | pass |
| Random read 64KB | 7.33 | 120029.30 | 2.11 ms | 2.04 | 3.13 | 3.85 | 10.24 | 262144 | 0 | 7.25 | +1.1% | 3.95 | -2.5% | pass |
| Sequential write 256KB | 14.80 | 60625.35 | 3.91 ms | 3.56 | 6.72 | 8.72 | 14.56 | 65536 | 0 | 13.69 | +8.1% | 9.24 | -5.7% | pass |
| Sequential read 256KB | 13.96 | 57186.74 | 4.40 ms | 3.33 | 14.35 | 18.48 | 24.97 | 65536 | 0 | 15.07 | -7.3% | 16.45 | +12.4% | pass |
| Random write 256KB | 6.55 | 26848.01 | 8.35 ms | 3.75 | 5.28 | 6.85 | 1465.67 | 65536 | 0 | 6.72 | -2.5% | 7.11 | -3.7% | pass |
| Random read 256KB | 13.38 | 54795.99 | 4.62 ms | 0.53 | 17.17 | 18.22 | 42.07 | 65536 | 0 | 14.10 | -5.1% | 17.69 | +3.0% | pass |
| Sequential write 1MB | 15.36 | 15723.61 | 15.93 ms | 15.53 | 21.89 | 24.77 | 32.64 | 16384 | 0 | 15.49 | -0.9% | 24.51 | +1.1% | pass |
| Sequential read 1MB | 8.41 | 8609.56 | 28.79 ms | 9.11 | 68.68 | 99.09 | 176.27 | 16384 | 0 | 9.26 | -9.2% | 88.60 | +11.8% | pass |
| Random write 1MB | 7.86 | 8047.15 | 28.05 ms | 10.68 | 16.19 | 834.67 | 1342.24 | 16384 | 0 | 7.89 | -0.4% | 834.67 | -0.0% | pass |
| Random read 1MB | 12.29 | 12583.72 | 19.97 ms | 20.05 | 23.20 | 24.51 | 34.26 | 16384 | 0 | 12.24 | +0.4% | 24.77 | -1.1% | pass |

## Failures and attribution

### Failure analysis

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

#### g-xfstests-renamed-dentry

- Class: **pre_existing_failure**
- Failure layer: **product**
- Root-cause confidence: **high**
- Root cause: File creation in a repeatedly renamed directory returns ENOENT
- Recommendation: track product dentry fix and retire the baseline entry
- Issue: **needs_human**

#### g-xfstests-rm-cp-cache

- Class: **pre_existing_failure**
- Failure layer: **product**
- Root-cause confidence: **high**
- Root cause: Repeated rm and cp under drop_caches yields EEXIST and data diffs
- Recommendation: track product cache fix and retire the baseline entry
- Issue: **needs_human**

### New failures

No new failures.

### Known failures

- generic/035
- generic/089
- generic/451
- generic/504
- generic/707
- generic/795

### Failed case summary

| Case | Suite | Status | Key error | Root group |
| --- | --- | --- | --- | --- |
| generic/035 | xfstests:generic | FAIL | nlink is 1, should be 0 | g-xfstests-nlink |
| generic/089 | xfstests:generic | FAIL | can t lock lock file t_mtab : No such file or directory | g-xfstests-lock-unlinked |
| generic/451 | xfstests:generic | FAIL | get stale data from buffer read | g-xfstests-stale-buffer-read |
| generic/504 | xfstests:generic | FAIL | lock info not found | g-xfstests-flock-owner |
| generic/707 | xfstests:generic | FAIL | output mismatch | g-xfstests-renamed-dentry |
| generic/795 | xfstests:generic | FAIL | SCRATCH_MNT/orig0 SCRATCH_MNT/fsv0 differ: char 524289, line 2068 | g-xfstests-rm-cp-cache |

### Failed case reconciliation

| Suite | Reported failures | Source failures | Delta |
| --- | --- | --- | --- |
| ltp:posix-cv-smoke | 0 | 0 | 0 |
| ltp:fsx | 0 | 0 | 0 |
| ltp:fs_perms_simple | 0 | 0 | 0 |
| ltp:smoketest | 0 | 0 | 0 |
| ltp:fs_bind | 0 | 0 | 0 |
| ltp:io | 0 | 0 | 0 |
| ltp:fs-jfs | 0 | 0 | 0 |
| nextest:ci-no-ufs | 0 | 0 | 0 |
| ltp:syscalls-jfs | 0 | 0 | 0 |
| xfstests:generic | 6 | 6 | 0 |

### Common root-cause groups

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

#### g-xfstests-renamed-dentry

- Model class: **pre_existing_failure**; confidence: **high**
- Recommendation: track product dentry fix and retire the baseline entry

#### g-xfstests-rm-cp-cache

- Model class: **pre_existing_failure**; confidence: **high**
- Recommendation: track product cache fix and retire the baseline entry

## Follow-up

### Defects and fixes

No new defects: the failures are pre-existing known-baseline failures. Clear them before the next GO decision, then rerun the lane.

- Related issue: **needs_human**

### Risks

- **6** known failures remain in the nightly baseline; they are pre-existing, not new regressions.
- xfstests:generic has 6 accepted baseline failures

### Next actions

Fix the failures and rerun the lane; do not publish a GO decision.

- track product fix and retire the baseline entry
- track product cache fix and retire the baseline entry
- track product lock fix and retire the baseline entry
- track product dentry fix and retire the baseline entry

## Publication note

This public report contains only sanitized test outcomes. Private execution evidence remains internal.

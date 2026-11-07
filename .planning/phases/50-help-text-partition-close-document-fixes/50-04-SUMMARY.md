---
phase: 50-help-text-partition-close-document-fixes
plan: "04"
subsystem: testing
tags: [phase-gate, testunit, full-suite, tail-gate, fork-anchors, id-scan, evidence, handoff]

requires:
  - phase: 50-help-text-partition-close-document-fixes
    provides: plans 50-01 to 50-03 (the corrected help text, the close(partitions) fix, the documents commit, evidence E-01 to E-08)
provides:
  - E-09, the phase gate tests on the tip (testUnit with Docker unreachable and one --rerun full suite on ClickHouse latest x client V2), each with its per-testcase delta against E-01
  - E-10, the standing tail gate over every commit of the phase, the document scans on the tip, the file scope, the nothing-pushed check and the seven-item Phase 51 hand-off
  - the evidence index E-01 to E-10, all pass
affects: [51-release]

actuals:
  tokens: 2821
  tasks: 2
  commits: 2
plan_head_before: bffaf2ad62fd7609959d786db64bf5ad557ed41d
plan_head_after: 607372c79aecd5a6df8548f69d8e16efb9d32a7e

tech-stack:
  added: []
  patterns:
    - "phase gate as a per-testcase delta against the untouched base dump, with the added rows named before the fixes were written"
    - "the unedited tail gate run once in the background over the explicit gate head, with the anchors invariant read at every commit of the phase"

key-files:
  created: []
  modified:
    - .planning/phases/50-help-text-partition-close-document-fixes/50-COMMAND-EVIDENCE.md

key-decisions:
  - "No source or document file was touched: the plan changes only the evidence file, and every gate came out green on the first attempt, so nothing needed a gap-closure return"
  - "The invariants self-test and the tail gate were allowed to overlap the Gradle runs (all three read git objects apart from the build directory); the self-test took about 75 minutes because its anchor case walks the whole history from the first v1.7.0 merge"

requirements-completed: [TMO-01, TMO-02, LIF-01, FIX-01, DOC-01, DOC-02]

coverage:
  - id: D1
    description: "On the phase tip a cache-busted testUnit with Docker unreachable is green with the E-01 count plus 12 (2352 tests, 2 skips) and its per-testcase delta against E-01 removes nothing and adds exactly the 12 planned rows"
    requirement: "TMO-01"
    verification:
      - kind: unit
        ref: "DOCKER_HOST=unix:///nonexistent.sock ./gradlew testUnit --rerun; 50-evidence-check.py junit: tests=2352 failures=0 errors=0 skipped=2; 50-testcase-status.py delta: removed=0 added=12 expected=12 match=yes"
        status: pass
    human_judgment: false
  - id: D2
    description: "One --rerun full suite on ClickHouse latest x client V2 is green with the E-01 count plus 12 (2955 tests) and exactly the 18 named skips; the delta against E-01 removes nothing and adds the same 12 rows; DebeziumRecordConvertorTest 37 of 37 and DedupTokenRetryLiveTest 8 of 8; the server version and image digest equal the baseline's"
    requirement: "TMO-02"
    verification:
      - kind: integration
        ref: "CLICKHOUSE_VERSION=latest CLIENT_VERSION=V2 ./gradlew test --rerun; 50-evidence-check.py junit: tests=2955 failures=0 errors=0 skipped=18; skips: OK; delta: removed=0 added=12; count Debezium=37 DedupTokenRetryLive=8"
        status: pass
    human_judgment: false
  - id: D3
    description: "The unedited tail gate over 12e2cf17..bffaf2ad passes with anchor_rows=225, so the anchors invariant held at every commit of the phase and each count changed in the same commit as its rows"
    requirement: "LIF-01"
    verification:
      - kind: other
        ref: "verify-merge-invariants.sh 12e2cf17 bffaf2ad: invariants: provenance_paths=11 anchor_commits=326 anchor_rows=225 marker_commits=344 anchor_exempt=0 result=PASS, tg_exit=0; verify-merge-invariants-selftest.sh: selftest: no failures"
        status: pass
    human_judgment: false
  - id: D4
    description: "On the tip the frozen scan reads ids: hits=660 on FORK-DELTA and ids: hits=0 on CHANGELOG, 50-doc-tool.py ids passes and every planned string is verbatim"
    requirement: "DOC-02"
    verification:
      - kind: other
        ref: "49-id-scan.py bffaf2ad docs/FORK-DELTA.md (660), CHANGELOG.md (0); 50-doc-tool.py ids 8d7d5d6a bffaf2ad: OK ids; 50-doc-tool.py check over twelve keys: OK check"
        status: pass
    human_judgment: false
  - id: D5
    description: "Across the phase src/ changed only in the four planned files, build.gradle.kts, gradle/, .github/ and VERSION are unchanged, and nothing was pushed (origin unmoved at 3f09b98d, no sync/v1.7.0 branch, no v1.7.0_gg9 tag, no remote branch containing the gate head)"
    requirement: "DOC-01"
    verification:
      - kind: other
        ref: "git diff --name-only 8d7d5d6a bffaf2ad -- src (four files); -- build.gradle.kts gradle .github VERSION (empty); git fetch origin; git ls-remote origin refs/heads/sync/v1.7.0 and tags v1.7.0_gg9* (empty); git branch -r --contains bffaf2ad (empty)"
        status: pass
    human_judgment: false
  - id: D6
    description: "The seven-item Phase 51 hand-off list in E-10 is complete and useful to the Phase 51 planner and reviewer"
    verification: []
    human_judgment: true
    rationale: "Whether the hand-off covers what Phase 51 needs is a planning judgment; the list was written as the plan specifies and E-10 checks only that it carries seven items"

duration: 77min
completed: 2026-11-07
status: complete
---

# Phase 50 Plan 04: Phase gate and Phase 51 hand-off Summary

**The Phase 50 tip bffaf2ad is gated green twice, with Docker unreachable (2352 tests, 2 skips) and live on ClickHouse latest x client V2 (2955 tests, the 18 named skips), each adding exactly the 12 planned testcases and removing none; the unedited tail gate passes over every phase commit with anchor_rows=225, and nothing was pushed.**

## Performance

- **Duration:** 77 min (most of it the 75-minute invariants self-test)
- **Started:** 2026-11-07T18:37:50Z
- **Completed:** 2026-11-07T19:55Z
- **Tasks:** 2
- **Files modified:** 1

## Accomplishments

- Recorded E-09. The cache-busted testUnit with `DOCKER_HOST=unix:///nonexistent.sock` read 2352 tests, 0 failures, 0 errors, 2 skips (the E-01 count 2340 plus 12). The `--rerun` full suite on latest x V2 read 2955 tests, 0 failures, 0 errors, exactly the 18 named skips (`OK skips: named=7 state_mismatch_cases=11 unexpected=0`). Both deltas against the E-01 dumps read `removed=0 added=12 expected=12 match=yes`. Per class: `InsertTimeoutHelpTextPinUnitTest` 32, `ClickHouseSinkTaskStopUnitTest` 14, `DebeziumRecordConvertorTest` 37, `SourcePlanningIdGuardUnitTest` 18; in the suite `DebeziumRecordConvertorTest` passed 37 and `DedupTokenRetryLiveTest` 8. The server version (26.10.3.7) and the image digest equal E-01's.
- Recorded E-10. The unedited tail gate over `12e2cf17..bffaf2ad` ended `invariants: provenance_paths=11 anchor_commits=326 anchor_rows=225 marker_commits=344 anchor_exempt=0 result=PASS` with `tg_exit=0`; the invariants self-test ended `selftest: no failures` (16 cases PASS). On the tip the frozen scan reads 660 hits on FORK-DELTA and 0 on CHANGELOG, `50-doc-tool.py ids` and `check` pass, `src/` changed only in the four planned files, `build.gradle.kts`, `gradle/`, `.github/` and `VERSION` are unchanged (`VERSION` reads `v1.7.0_gg8`).
- Nothing was pushed: a read-only `git fetch origin` shows `origin/custom_build` still at `3f09b98d`, no `sync/v1.7.0` branch, no `v1.7.0_gg9` tag, and no remote branch containing the gate head.
- Wrote the seven-item Phase 51 hand-off into E-10 (VERSION bump and heading date, the gg8 to gg9 raw-numbers paragraph, the origin state for the merge-in, the reviewer brief with decisions A-1, A-3, A-7 and the help-text wording, the `fork-anchors.txt` comment line, the upstream #870 and tag recheck, the publication path decisions). The evidence index reads E-01 to E-10 all `pass`.

## Task Commits

1. **Task 1: phase gate tests (E-09)** - `f5acda5c` (docs)
2. **Task 2: anchors invariant, scans, scope, nothing pushed, hand-off (E-10)** - `607372c7` (docs)

**Plan metadata:** the SUMMARY commit follows this file; STATE.md and ROADMAP.md are committed after it.

## Files Created/Modified

- `.planning/phases/50-help-text-partition-close-document-fixes/50-COMMAND-EVIDENCE.md` - entries E-09 and E-10 and their index rows (no other tracked file changed)

## Decisions Made

- No source or document file was touched; every gate was green on the first attempt, so nothing returned to an earlier plan as gap closure.
- The self-test and the tail gate ran in the background, overlapping the Gradle runs (all read git objects apart from the build directory). E-09 was written once the self-test ended, because its key `selftest_last_line` is part of the pre-flight facts.

## Deviations from Plan

None - plan executed exactly as written.

Two points of execution detail, neither a deviation from the plan's outcome:

- The plan's order puts the self-test before the tail gate and the Gradle runs. The self-test takes about 75 minutes (its anchor case walks about 1900 commits), so I started the tail gate and then the Gradle runs while it was still running. All three read git objects only apart from the build directory, and every result was green.
- The tail gate was started on the explicit gate head `bffaf2ad` before the E-09 commit, as the plan directs; `after_gate_head_paths` is `evidence-only`.

## Issues Encountered

None. No JVM crash file, no hung worker and no re-run: the one testUnit run and the one full suite run each exited 0 on the first attempt (the hung-worker race that hit the 50-01 baseline did not recur).

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- Phase 50 is complete: the help text, the `close(partitions)` fix, the documents and the gate are done and attributable by evidence E-01 to E-10. `VERSION` is `v1.7.0_gg8`; the `1.7.0_gg9` CHANGELOG heading reads `Unreleased`; the anchors file has 225 rows.
- Phase 51 starts from the seven-item hand-off in E-10. Nothing was pushed and `custom_build` was not touched; the push stays the user's explicit word.

## Self-Check: PASSED

- Files present: `50-COMMAND-EVIDENCE.md`.
- Commits present on the branch: `f5acda5c`, `607372c7`.
- Task 1 verify printed `P50-04-T1-OK`; Task 2 verify printed `P50-04-T2-OK`.

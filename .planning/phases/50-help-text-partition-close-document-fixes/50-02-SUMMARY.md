---
phase: 50-help-text-partition-close-document-fixes
plan: "02"
subsystem: testing
tags: [kafka-connect, sink-task, close-partitions, try-finally, delivery-strategy, junit5, fork-anchors, fork-delta]

requires:
  - phase: 50-help-text-partition-close-document-fixes
    provides: plan 50-01 evidence E-01..E-04, the E-04 testUnit status dump and the 223-row anchors mirror
provides:
  - ClickHouseSinkTask.close(partitions) with the delivery strategy's close in a finally
  - seven Docker-free testcases in ClickHouseSinkTaskStopUnitTest pinning it, run red first
  - fork-anchors.txt finally row 1 to 2 plus two LIF-01 rows (225 rows)
  - FORK-DELTA item 13 without the close(partitions) residual, and the writer row with four residuals
  - Phase 50 evidence E-05..E-07 and the expected-added list
affects: [50-03, 50-04, 51-release]

actuals:
  tokens: 6935
  tasks: 2
  commits: 5
plan_head_before: e212c3c6af0981596e6da9b54eb1e42b2cdd9387
plan_head_after: 39096a368b1bebf9d6ee74ad0b2e363d69418612

tech-stack:
  added: []
  patterns:
    - "reflection-seam pin without Mockito: a CountingStateProvider whose onPartitionRemoved throws a scripted failure and a CountingCloseStrategy that records its call and the removals seen"
    - "red-first with a committed expected-added list, then a per-testcase delta against the previous gate dump"

key-files:
  created:
    - .planning/phases/50-help-text-partition-close-document-fixes/50-lif-expected-added.tsv
  modified:
    - src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTask.java
    - src/test/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTaskStopUnitTest.java
    - .planning/scripts/fork-anchors.txt
    - docs/FORK-DELTA.md
    - .planning/phases/50-help-text-partition-close-document-fixes/50-COMMAND-EVIDENCE.md

key-decisions:
  - "close(partitions) keeps the proxy removal first and moves the strategy close into a finally with no catch, so the removal's own exception still reaches the worker"
  - "The outcome when both the removal and the strategy close throw is neither pinned nor claimed (A-3); FORK-DELTA says only that it is not pinned"
  - "The pin is additions only (0 deleted lines), so item 13 states no case count"

requirements-completed: [LIF-01, DOC-02]

coverage:
  - id: D1
    description: "When the proxy task's partition removal throws inside close(partitions), the delivery strategy's close still runs once with the same partitions, the two buffered strategies drop the records of the closed partition without inserting them, and the removal's exception reaches the caller"
    requirement: "LIF-01"
    verification:
      - kind: unit
        ref: "src/test/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTaskStopUnitTest.java#proxyRemovalFailureStillClosesTheDeliveryStrategy,proxyRemovalFailureStillDropsTheBufferedRecordsOfEachShippedStrategy (14 cases green; 3 red on the unchanged tree)"
        status: pass
    human_judgment: false
  - id: D2
    description: "The production diff is the try/finally only (numstat 8 5), the pin deletes no existing line, the anchors mirror reads rows=225 bad=0, and the whole unit suite lost nothing and gained exactly the 7 expected rows"
    requirement: "LIF-01"
    verification:
      - kind: other
        ref: "50-doc-tool.py same e212c3c6 50-doc-edits.json close_fix anchors_lif; 50-evidence-check.py anchors --rows 225; 50-testcase-status.py delta: removed=0 added=7 expected=7 match=yes"
        status: pass
    human_judgment: false
  - id: D3
    description: "FORK-DELTA item 13 no longer lists the close(partitions) residual, states the fix with its pin, and carries no planning identifier; the writer row counts four residuals"
    requirement: "DOC-02"
    verification:
      - kind: other
        ref: "50-doc-tool.py same 9ec75501 50-doc-edits.json fd_item13 fd_line39; 50-doc-tool.py ids 8d7d5d6a 14e00c7a --only item13: OK ids; 49-id-scan.py: ids: hits=729; strict hygiene scan of the added lines: 0 hits"
        status: pass
    human_judgment: false
  - id: D4
    description: "The item 13 prose reads accurately and clearly to a maintainer"
    verification: []
    human_judgment: true
    rationale: "The planned wording was applied verbatim and checked for claims against the pin, but whether the paragraph reads well is a reading judgment"

duration: 4min
completed: 2026-11-07
status: complete
---

# Phase 50 Plan 02: close(partitions) fix Summary

**ClickHouseSinkTask.close(partitions) now runs the delivery strategy's close in a finally after the proxy task's partition removal, pinned red-first by seven Docker-free cases (3 red on the unchanged tree), with the finally anchor row moved 1 to 2 and FORK-DELTA item 13 stripped of the residual.**

## Performance

- **Duration:** 4 min
- **Started:** 2026-11-07T18:28:15Z
- **Completed:** 2026-11-07T18:32:30Z
- **Tasks:** 2
- **Files modified:** 6

## Accomplishments

- Pinned the behaviour before touching `src/main`: with seven testcases added to `ClickHouseSinkTaskStopUnitTest` (additions only, no Mockito, reflection seam, no Docker) the class ran 14 cases on the unchanged tree and exactly 3 failed by `AssertionFailedError` for the stated reasons (`the delivery strategy must have been closed once ==> expected: <1> but was: <0>`, and `close must drop the records buffered for the closed partition ==> expected: <0> but was: <3>` for the two buffered strategies); 11 passed. The red run and the 7-row expected-added list were committed before the fix.
- Fixed `close(partitions)` with a `try`/`finally` (numstat 8 5): the proxy removal stays first, the strategy close sits in the `finally`, no `catch`, no comment, nothing else in `ClickHouseSinkTask.java` changed. The pin ran 14/14 green with a byte-identical test file; the neighbour classes `ProxySinkTaskStopUnitTest` and `SourcePlanningIdGuardUnitTest` ran 24/24 green.
- Moved the `} finally {` anchor row from 1 to 2 and added `proxySinkTask.onPartitionRemoved(partitions);` and `deliveryStrategy.close(partitions);` (both LIF-01) in the fix commit; the mirror reads `rows=225 bad=0` and `50-doc-tool.py same` against the base prints `OK same`.
- Gated the fix on its own tree: cache-busted testUnit with Docker unreachable ran 2352 tests, 0 failures, 0 errors, 2 skips, and the per-testcase delta against the 50-01 gate dump removed nothing and added exactly the 7 expected rows.
- Rewrote FORK-DELTA item 13 and the writer row from the planned strings: the `close(partitions)` residual sentence is gone, the fix and its pin are stated, the both-throw case is stated as not pinned, the writer row counts four residuals, and the frozen identifier scan reads `ids: hits=729` (739 at the base minus the 10 removed from item 13).

## Task Commits

1. **Task 1: close(partitions) pin red, then the try/finally** - `4c9053f2` (docs: E-05 and the expected-added list, committed before the fix), `9ec75501` (fix: the try/finally, the pin and the anchors), `06b58a4c` (docs: E-06)
2. **Task 2: fix gate and FORK-DELTA item 13** - `14e00c7a` (docs: FORK-DELTA item 13 and the writer row), `39096a36` (docs: E-07)

**Plan metadata:** the SUMMARY commit follows this file; STATE.md and ROADMAP.md are committed after it.

## Files Created/Modified

- `src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTask.java` - `close(partitions)` wrapped in try/finally; nothing else
- `src/test/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTaskStopUnitTest.java` - seven testcases, `CountingCloseStrategy`, removal hooks on `CountingStateProvider`, constants, class Javadoc paragraph; 143 lines added, 0 deleted
- `.planning/scripts/fork-anchors.txt` - finally row 2, two new LIF-01 rows (225 rows)
- `docs/FORK-DELTA.md` - item 13 and the writer row (2 lines changed)
- `.planning/phases/50-help-text-partition-close-document-fixes/50-lif-expected-added.tsv` - the 7 expected added testcase rows
- `.planning/phases/50-help-text-partition-close-document-fixes/50-COMMAND-EVIDENCE.md` - entries E-05..E-07 and their index rows

## Decisions Made

- The removal's own exception reaches the caller (no `catch`, no suppressed-exception step); the pin asserts `assertSame` on the scripted instance.
- The both-throw outcome is neither pinned nor claimed (A-3); no case sets both `removeFailure` and `closeFailure`.
- Item 13 states no case count for `ClickHouseSinkTaskStopUnitTest` (A-4), so adding cases later does not stale the document.

## Deviations from Plan

None - plan executed exactly as written.

## Issues Encountered

- The `Recorded` timestamps of E-05 and E-06 (18:30:30Z and 18:31:10Z) were written a little ahead of the wall clock at commit time (about 30 s and 25 s). They were typed from an estimate before the run finished and are not corrected, since committed evidence is never edited; E-07 was stamped after reading the clock. The facts in every entry are measured.
- No JVM crash, no core dump and no hung worker occurred in this plan; every Gradle run exited as expected (red exit 1 for the three planned failures, all others 0). No full-suite run is part of this plan.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- Ready for plan 50-03 (CHANGELOG `1.7.0_gg9` section and the remaining FORK-DELTA edits). Anchors mirror `rows=225 bad=0`; testUnit total is 2352 after this plan (E-07 dump is the baseline for the next delta); `ids: hits=729` is the whole-file count after item 13, with 660 expected after the five paragraphs are done.
- Nothing was pushed; the branch is `sync/v1.7.0` and `custom_build` was not touched.

## Self-Check: PASSED

- Files present: `ClickHouseSinkTask.java`, `ClickHouseSinkTaskStopUnitTest.java`, `fork-anchors.txt`, `FORK-DELTA.md`, `50-lif-expected-added.tsv`, `50-COMMAND-EVIDENCE.md`.
- Commits present on the branch: `4c9053f2`, `9ec75501`, `06b58a4c`, `14e00c7a`, `39096a36`.
- Both task verify blocks printed `P50-02-T1-OK` and `P50-02-T2-OK`.

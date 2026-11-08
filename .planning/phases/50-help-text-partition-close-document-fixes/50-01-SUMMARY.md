---
phase: 50-help-text-partition-close-document-fixes
plan: "01"
subsystem: testing
tags: [connector-config, help-text, deduplication, insert-timeout, junit5, fork-anchors]

requires:
  - phase: 47-task-stop-retry-classification
    provides: the InsertTimeoutHelpTextPinUnitTest pin and the evidence conventions this plan extends
provides:
  - the corrected clickhouseClientInsertTimeoutMs help text (async=false scope, token scope, deduplication-log condition)
  - pin rows H5 (rewritten), H18, H19, H20 and two more retired phrases
  - three fork-anchors.txt rows (TMO-01 x1, TMO-02 x2)
  - Phase 50 evidence E-01..E-04 and the expected-added list
affects: [50-02, 50-03, 50-04, 51-release]

actuals:
  tokens: 7250
  tasks: 2
  commits: 4
plan_head_before: 8d7d5d6ac14ce2a8f1146245af003b8773d6bade
plan_head_after: 57fe33c6cbc20d4624b316e6d818c1461da4355a

tech-stack:
  added: []
  patterns:
    - "red-first help-text pin: the pin edit is run red on the unchanged text and committed with the expected added testcase rows before the fix"
    - "per-testcase status delta against a baseline dump proves nothing was lost and exactly the planned rows were added"

key-files:
  created:
    - .planning/phases/50-help-text-partition-close-document-fixes/50-COMMAND-EVIDENCE.md
    - .planning/phases/50-help-text-partition-close-document-fixes/50-tmo-expected-added.tsv
  modified:
    - src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkConfig.java
    - src/test/java/com/clickhouse/kafka/connect/sink/InsertTimeoutHelpTextPinUnitTest.java
    - .planning/scripts/fork-anchors.txt

key-decisions:
  - "Token reuse is not scoped to exactly-once mode: the help text says the retry reuses insert_deduplication_token except with exactlyOnce=false and ignorePartitionsWhenBatching=true, where no token is sent (A-2)"
  - "ClickHouse drops the retried batch only when the target table keeps a deduplication log; a MergeTree table without a window stores the batch a second time"
  - "A hung full-suite worker (port race in UnvettedRetriableCodesWarnUnitTest) is an environment event, killed and re-run once, both attempts recorded in E-01"

requirements-completed: [TMO-01, TMO-02]

coverage:
  - id: D1
    description: "The clickhouseClientInsertTimeoutMs help text scopes the client V2 progress limit to async=false and names the deduplication-log condition and the token scope"
    requirement: "TMO-01, TMO-02"
    verification:
      - kind: unit
        ref: "src/test/java/com/clickhouse/kafka/connect/sink/InsertTimeoutHelpTextPinUnitTest.java#H5,H18,H19,H20 and the retired phrases (32 cases green, 6 red before the fix)"
        status: pass
    human_judgment: false
  - id: D2
    description: "The fix is its own commit holding only the documentation string, the pin and the anchors rows, and the whole unit suite lost nothing"
    requirement: "TMO-01"
    verification:
      - kind: other
        ref: "50-doc-tool.py same B0 50-doc-edits.json help_text pin anchors_tmo; testunit delta removed=0 added=5; anchors rows=223 bad=0"
        status: pass
    human_judgment: false
  - id: D3
    description: "The wording of the help text reads correctly to an operator choosing a deduplication setup"
    verification: []
    human_judgment: true
    rationale: "Whether the sentence is clear to an operator is a reading judgment; the pin proves the clauses exist, not that they are well phrased"

duration: 23min
completed: 2026-11-07
status: complete
---

# Phase 50 Plan 01: Help-text fix Summary

**The clickhouseClientInsertTimeoutMs help text now scopes the client V2 progress limit to async=false and states that a retried batch is dropped only when the target table keeps a deduplication log, pinned red-first by six new or rewritten pin cases and three anchor rows.**

## Performance

- **Duration:** 23 min
- **Started:** 2026-11-07T18:03:00Z
- **Completed:** 2026-11-07T18:27:00Z
- **Tasks:** 2
- **Files modified:** 5

## Accomplishments

- Measured a green, attributable baseline on the untouched tip: cache-busted testUnit with Docker unreachable (2340 tests, 2 skips) and one full suite on ClickHouse 26.10.3.7 (latest) with client V2 (2943 tests, 18 named skips, `DedupTokenRetryLiveTest` 8 of 8), image digest recorded.
- Proved the pin red for the stated reason before the fix: with the pin edited and `src/main` equal to the base, 32 cases ran, exactly six failed by `AssertionFailedError` (H5, H18, H19, H20 and the two newly retired phrases) and 26 passed; the red run and the five expected added rows were committed first.
- Replaced two documentation strings in `ClickHouseSinkConfig` (numstat 4 2): the progress clause now reads "On client V2 with async=false (the default)", and the retry clause says the retry reuses `insert_deduplication_token` except with `exactlyOnce=false` and `ignorePartitionsWhenBatching=true`, and that ClickHouse drops the retried batch only when the target table keeps a deduplication log (ReplicatedMergeTree within its windows, or MergeTree with `non_replicated_deduplication_window` above 0; the default is 0).
- Gated the fix on its own tree: testUnit 2345 tests, 0 failures, 2 skips, and the per-testcase delta against the baseline removes nothing and adds exactly the five expected rows.

## Task Commits

1. **Task 1: Base and help-text tracer** - `e055bdc1` (docs: E-01, E-02 and the expected-added list), `6e090828` (fix: the help-text change, pin and anchors), `22b5eafe` (docs: E-03)
2. **Task 2: Help-text fix gate** - `57fe33c6` (docs: E-04)

**Plan metadata:** the SUMMARY commit follows this file; STATE.md and ROADMAP.md are committed after it.

## Files Created/Modified

- `src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkConfig.java` - the two replaced documentation-string literals of `clickhouseClientInsertTimeoutMs`; nothing else
- `src/test/java/com/clickhouse/kafka/connect/sink/InsertTimeoutHelpTextPinUnitTest.java` - H5 rewritten in place, H18, H19, H20 added, two retired phrases added; no assertion removed or loosened
- `.planning/scripts/fork-anchors.txt` - three Phase 50 rows (rows=223)
- `.planning/phases/50-help-text-partition-close-document-fixes/50-COMMAND-EVIDENCE.md` - header, index E-01..E-10, entries E-01..E-04
- `.planning/phases/50-help-text-partition-close-document-fixes/50-tmo-expected-added.tsv` - the five expected added testcase rows

## Decisions Made

- Token reuse is described as holding in every mode except `exactlyOnce=false` with `ignorePartitionsWhenBatching=true` (A-2), not as exactly-once-only.
- The pin carries the token scope and the deduplication-log condition in one row (H18) so dropping or rewording either fails it.
- `fmt_cfg` is recorded as `preexisting`: Spotless moves only the import block of `ClickHouseSinkConfig.java`, which is rewritten at the base commit too and holds no line of this change; the main-tree file was kept as committed.

## Deviations from Plan

None - plan executed exactly as written.

The one unplanned event is environmental and is recorded in E-01 (see Issues Encountered); no code or test was changed because of it.

## Issues Encountered

- **Full-suite attempt 1 hung.** The Gradle test worker waited more than nine minutes in `UnvettedRetriableCodesWarnUnitTest`: its `closedPort()` helper binds a socket on port 0 and closes it, and the colima ssh port forwarder was listening on that same loopback port by the time the connector started, accepted the connection and never answered, so the client ping waited on a socket read without limit. This is a test-side environment race, not an OpenJ9 crash (no core dump, no exit 255) and not related to this plan. The worker was killed (Gradle exit 1, log kept as `suite-base-attempt1-hung.log`), the attempt was discarded and the suite was re-run once with the same command: green in 3 min 13 s. Later plans can meet the same race on a full-suite run; the handling is the same.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- Ready for plan 50-02 (`close(partitions)` try/finally and its pins). The anchors mirror reads rows=223 bad=0; the next plan's fix commit takes it to 225.
- The testUnit baseline for the later plans' deltas is the E-01 dump (2340 tests); after this plan the unit total is 2345.
- `origin/custom_build` was unchanged at `3f09b98d` at the start of the plan, no sync branch or gg9 tag exists on origin, and nothing was pushed.

## Self-Check: PASSED

- Files present: `50-COMMAND-EVIDENCE.md`, `50-tmo-expected-added.tsv`, `ClickHouseSinkConfig.java`, `InsertTimeoutHelpTextPinUnitTest.java`, `fork-anchors.txt`.
- Commits present on the branch: `e055bdc1`, `6e090828`, `22b5eafe`, `57fe33c6`.
- Both task verify blocks printed `P50-01-T1-OK` and `P50-01-T2-OK`.

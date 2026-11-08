---
phase: 50-help-text-partition-close-document-fixes
plan: "03"
subsystem: docs
tags: [changelog, fork-delta, debezium, issue-870, release-docs, id-scan, fork-anchors]

requires:
  - phase: 50-help-text-partition-close-document-fixes
    provides: plans 50-01 and 50-02 (the corrected help text, the close(partitions) fix, FORK-DELTA item 13 without planning identifiers, the E-07 gate)
provides:
  - CHANGELOG.md unreleased 1.7.0_gg9 section (the #870 monotonic MySQL _version with its rollback consequence, the close(partitions) fix, the corrected help text with its token scope)
  - FORK-DELTA line 5 and a new release paragraph that describe v1.7.0_gg8 as published and v1.7.0_gg9 in wording that stays true after the push
  - FORK-DELTA #870 row without the quick-task name and with the binlog-file-sequence rollback qualification
  - FORK-DELTA item 14 with the corrected help-text sentence
  - FORK-DELTA rows 48 and 55 and items 14 and 17 without planning identifiers (frozen scan 739 to 660)
  - Phase 50 evidence E-08 including the DOC-01 locator and INT-9 disposition
affects: [50-04, 51-release]

actuals:
  tokens: 26300
  tasks: 2
  commits: 2
plan_head_before: 7f5a72f5c746292d68c7256897b31001aa6c342d
plan_head_after: 2252652b1231cf51ee931e8efc1129f9538c2877

tech-stack:
  added: []
  patterns:
    - "exact-string documents applied from a plan-time JSON with an apply, check and same triple, then a frozen identifier scan as the acceptance test"
    - "paragraph-scoped rewording with once-only replacements and a tool that proves no number or identifier-free backtick span was lost"

key-files:
  created: []
  modified:
    - CHANGELOG.md
    - docs/FORK-DELTA.md
    - .planning/phases/50-help-text-partition-close-document-fixes/50-COMMAND-EVIDENCE.md

key-decisions:
  - "Decision A-1 (user-confirmed: five paragraphs only) applied as stated: whole-file frozen scan reads 660, not 0; requirement IDs outside the five paragraphs stay"
  - "The 30 DOC-02 replacements are applied by a once-only exact-replacement script instead of 30 Edit calls; each old string had to occur exactly once or nothing was written"
  - "The row 48 R5 replacement is anchored on the preceding test class name, because row 49 carries the same phrase and must keep its identifiers"

requirements-completed: [FIX-01, DOC-01, DOC-02, TMO-01, TMO-02, LIF-01]

coverage:
  - id: D1
    description: "CHANGELOG.md starts with the unreleased 1.7.0_gg9 section, equal byte for byte to the planned text, with the #870 bullet (layout, fallback rules, failover limit, upstream issue, pin, rollback consequence qualified to a binlog file sequence of at least 1), the close(partitions) bullet and the help-text bullet with its token scope; the published gg8 section is unchanged"
    requirement: "FIX-01"
    verification:
      - kind: other
        ref: "50-doc-tool.py same <B0> 50-doc-edits.json changelog_gg9 (OK same); 49-id-scan.py 3f9cafb1 CHANGELOG.md (ids: hits=0); the Task 2 verify phrase check (changelog gg9 missing: [])"
        status: pass
    human_judgment: false
  - id: D2
    description: "DebeziumRecordConvertorTest passes 37 of 37 with Docker unreachable on the phase tree"
    requirement: "FIX-01"
    verification:
      - kind: unit
        ref: "DOCKER_HOST=unix:///nonexistent.sock ./gradlew testUnit --rerun --tests '*DebeziumRecordConvertorTest*'; 50-evidence-check.py junit: tests=37 failures=0 errors=0 skipped=0"
        status: pass
    human_judgment: false
  - id: D3
    description: "FORK-DELTA describes v1.7.0_gg8 as published and v1.7.0_gg9 with no SHA, future tense, not-yet or Unreleased; the #870 row carries UP-870, the pin and the qualified rollback sentence and no task name; DOC-01's line 318 locator is dispositioned (INT-9 is a stale locator, resolved except line 5, which this commit fixes)"
    requirement: "DOC-01"
    verification:
      - kind: other
        ref: "Task 2 verify: gg9 wording python check, 'will be created' count 0, 'quick task' count 0, the DOC-01 locator checks re-derived from git objects, E-08 31 checks 0 failed"
        status: pass
    human_judgment: false
  - id: D4
    description: "Rows 48 and 55 and items 14 and 17 of FORK-DELTA carry zero hits of the frozen identifier pattern and keep every number and identifier-free backtick span; every other line keeps its identifier multiset; whole-file scan 660"
    requirement: "DOC-02"
    verification:
      - kind: other
        ref: "50-doc-tool.py ids <B0> <D2>: OK ids, base_hits=739 new_hits=660 outside_equal=yes; 49-id-scan.py <D2> docs/FORK-DELTA.md: ids: hits=660; strict hygiene scan of the added lines: 0 hits"
        status: pass
    human_judgment: false
  - id: D5
    description: "The rewritten sentences of the four paragraphs, the item 14 help-text sentence and the CHANGELOG bullets read accurately and clearly to a maintainer or an operator"
    verification: []
    human_judgment: true
    rationale: "Planned wording was applied verbatim and the rewording followed rules R1 to R7, and the tools prove claims, numbers and identifiers, but whether the prose reads well, including the three phrases chosen at execution time (retried attempt included, measured before and after the fix, a count gave), is a reading judgment"

duration: 3min
completed: 2026-11-07
status: complete
---

# Phase 50 Plan 03: Documents commit Summary

**CHANGELOG gains the unreleased 1.7.0_gg9 section (the #870 monotonic MySQL `_version` with its rollback consequence, the `close(partitions)` fix and the corrected help text), FORK-DELTA describes gg8 as published and gg9 without a SHA, and the five older paragraphs lose their planning identifiers (frozen scan 739 to 660), all in one commit with the #870 pin 37/37 green with Docker unreachable.**

## Performance

- **Duration:** 3 min
- **Started:** 2026-11-07T18:33:41Z
- **Completed:** 2026-11-07T18:36:15Z
- **Tasks:** 2
- **Files modified:** 3

## Accomplishments

- Applied the five planned keys (`changelog_gg9`, `fd_line5`, `fd_line69`, `fd_item14`, `fd_gg9`) with `50-doc-tool.py apply`; `check` printed `OK check` for all seven keys of the phase and `same` printed `OK same: changelog_gg9`, so CHANGELOG.md is the base plus exactly the planned gg9 section and the published gg8 section is untouched.
- Ran `DebeziumRecordConvertorTest` with `DOCKER_HOST=unix:///nonexistent.sock`: 37 tests, 0 failures, 0 errors, 0 skipped, exit 0.
- Reworded rows 48 and 55 and items 14 and 17 by rules R1 to R7 (30 once-only replacements). The tool reported `base_hits=739 new_hits=660 outside_equal=yes` with no lost number or backtick span; the frozen gg8 scan reads `ids: hits=660` on FORK-DELTA and `ids: hits=0` on CHANGELOG at the commit; the strict hygiene scan of the 46 added lines found 0 hits.
- Made the one documents commit `3f9cafb1` holding exactly `CHANGELOG.md` and `docs/FORK-DELTA.md`; no `src/`, anchors, build, gradle, `.github` or `VERSION` path changed since the 50-02 fix.
- Recorded E-08, including DOC-01's locator: the "line 318" of REQUIREMENTS DOC-01 and of audit INT-9 is the gg8 paragraph of the audited tree (318), which 4d080ec5 moved to 319 (line 318 is blank at the base); line 319 reads published on 2026-11-06 with 3f09b98d, and the only stale publication phrase at the base was on line 5, which the commit fixes (none remain).

## Task Commits

1. **Task 1: apply the planned strings and run the #870 pin** - no commit, by plan (the orchestrator asked for one documents commit)
2. **Task 2: DOC-02 rewording, scoped acceptance, documents commit and E-08** - `3f9cafb1` (docs: CHANGELOG and FORK-DELTA), `2252652b` (docs: E-08)

**Plan metadata:** the SUMMARY commit follows this file; STATE.md and ROADMAP.md are committed after it.

## Files Created/Modified

- `CHANGELOG.md` - new `# 1.7.0_gg9, Unreleased` section (38 lines added, nothing removed)
- `docs/FORK-DELTA.md` - line 5, the #870 row, item 14, the gg9 release paragraph, rows 48 and 55, items 14 and 17 (14 lines changed)
- `.planning/phases/50-help-text-partition-close-document-fixes/50-COMMAND-EVIDENCE.md` - entry E-08 and its index row

## Decisions Made

- A-1 (user-confirmed: five paragraphs only) was applied literally: the whole-file count is 660, and the requirement IDs that remain on other lines are the "Pinned by" IDs that `fork-anchors.txt` reuses.
- The DOC-02 replacements ran as one script of exact once-only replacements (it writes nothing unless every old string occurs exactly once) rather than 30 separate Edit calls; the result is the same unique-substring edits, proven by `ids`.
- Where a rule left a dangling phrase, I used the shortest plain wording: `retried attempt included`, `measured before and after the fix`, `a count gave 2500 rows at once`. No number, measured value or test class name was dropped.

## Deviations from Plan

None - plan executed exactly as written.

Two points of execution detail, neither a deviation from the plan's outcome:

- The R5 replacement for row 48 could not be the bare phrase the rules quote, because row 49 (outside the five paragraphs) carries the same `the Phase 45 rows of ...` text and must keep its identifier. I anchored the replacement on the preceding `WriterFailureClassificationUnitTest` so it matched once; the `ids` tool confirms row 49 is unchanged.
- The Task 1 verify checks `git diff --name-only HEAD` equals exactly the two documents. The pre-existing `.planning/state.json` modification (allowed by the objective, never committed) also appears there, so I checked the other clauses of the verify individually; the two documents are the only other modified paths.

## Issues Encountered

None. No JVM crash, no core dump and no hung worker; the one Gradle run exited 0.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- Ready for plan 50-04 (phase gate: full testUnit and one full suite with the per-testcase delta, the standing tail gate, and the Phase 51 hand-off list). Anchors mirror stays `rows=225`; the documents commit `3f9cafb1` is the tip of the document work and `VERSION` is still `v1.7.0_gg8`.
- For Phase 51: the `1.7.0_gg9` heading is `Unreleased` and the FORK-DELTA gg8-to-gg9 raw-numbers paragraph is not written (A-6); nothing was pushed and `custom_build` was not touched.

## Self-Check: PASSED

- Files present: `CHANGELOG.md`, `docs/FORK-DELTA.md`, `50-COMMAND-EVIDENCE.md`.
- Commits present on the branch: `3f9cafb1`, `2252652b`.
- Task 2 verify printed `P50-03-T2-OK`; Task 1's clauses all held (see the note on `.planning/state.json`).

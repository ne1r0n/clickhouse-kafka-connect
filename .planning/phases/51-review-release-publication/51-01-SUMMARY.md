---
phase: 51-review-release-publication
plan: "01"
subsystem: release
tags: [release, merge-in, version-bump, changelog, fork-delta, fork-anchors, baseline-tag]

requires:
  - phase: 50-help-text-partition-close-document-fixes
    provides: the gg9 code changes, the Phase 50 gate totals (2352 and 2955) and the CHANGELOG section this plan audits
provides:
  - sync/v1.7.0 holds the published gg8 merge (tree-neutral merge commit 74ab0caa), left count 0
  - the local rollback tag pre-v1.7.0_gg9 on 3f09b98d, not pushed
  - VERSION v1.7.0_gg9 with its fork-anchors.txt row in one commit
  - the audited 1.7.0_gg9 CHANGELOG section (Unreleased heading kept)
  - docs/FORK-DELTA.md final for gg9 with every number measured once
  - Phase 51 evidence header, index E-01..E-18 and entries E-01..E-04
affects: [51-02, 51-03, 51-04]

actuals:
  tokens: 17531
  tasks: 3
  commits: 9
plan_head_before: 4814edbe52462b1c6e39268019f5b51a2ea05f58
plan_head_after: 9d998ff0da8ed2531a2819ba3ca6a89ebaa7e0bc

tech-stack:
  added: []
  patterns:
    - "tree-neutral --no-ff merge of origin/custom_build by SHA makes the published release tag an ancestor so the baseline pipe picks it"
    - "claim audit table per CHANGELOG bullet: each claim pinned by a named case or marked derived, with a qualifier in the closing sentence"

key-files:
  created:
    - .planning/phases/51-review-release-publication/51-COMMAND-EVIDENCE.md
  modified:
    - VERSION
    - .planning/scripts/fork-anchors.txt
    - CHANGELOG.md
    - docs/FORK-DELTA.md

key-decisions:
  - "The #870 closing sentence names the fallback to the GTID sequence and to source.pos, not 'the previous rules', because the SQL Server and 0 steps are not pinned behind an unusable source.file"
  - "No release-identity CHANGELOG bullet: neither MBeanNameUnitTest nor ClientEndpointAndOptionsPinUnitTest reads the version constant"
  - "The FORK-DELTA test-tree row moved by one file (DebeziumRecordConvertorTest), so it was corrected in the same commit"

requirements-completed: [REL-01, REL-03]

coverage:
  - id: D1
    description: "origin/custom_build is merged into sync/v1.7.0 by a tree-neutral merge commit; left count 0; tail gate on the merge reads PASS with anchor_rows=225; baseline for v1.7.0_gg9 picks v1.7.0_gg8"
    requirement: "REL-03"
    verification:
      - kind: other
        ref: "P51-01-T1-OK (51-01-PLAN.md Task 1 verify); tail gate line in E-01: anchor_rows=225 result=PASS"
        status: pass
    human_judgment: false
  - id: D2
    description: "VERSION reads v1.7.0_gg9 through bump_version.py with its anchors row in one two-file commit; the generated ARTIFACT_VERSION agrees after clean"
    requirement: "REL-01"
    verification:
      - kind: unit
        ref: "BumpVersionScriptUnitTest, BaselineTagScriptUnitTest, MBeanNameUnitTest, ClientEndpointAndOptionsPinUnitTest (87 tests, 0 failures, Docker unreachable); P51-01-T1-OK"
        status: pass
    human_judgment: false
  - id: D3
    description: "The 1.7.0_gg9 CHANGELOG section states each change at the strength of its pin, keeps the Unreleased heading and every released section byte-identical"
    requirement: "REL-01"
    verification:
      - kind: other
        ref: "P51-01-T2-OK; 51-changelog-check.py check ... --heading unreleased; claim audit table in E-03 (23 claims, 16 pinned, 7 derived)"
        status: pass
    human_judgment: true
    rationale: "Whether each derived statement is worded at the right strength is a reading judgment; the independent review in plan 51-02 covers it"
  - id: D4
    description: "docs/FORK-DELTA.md is final for gg9: row 75, the recount, the after-gg9 numbers and paragraph, the gate totals, the release paragraph"
    requirement: "REL-01"
    verification:
      - kind: other
        ref: "P51-01-T3-OK; 51-doc-check.py numbers; 51-fd-recount.py --expect identical=29 import_only=14 modified=20 new=10 differ=44 -- HEAD; 51-id-scan.py hits=660"
        status: pass
    human_judgment: true
    rationale: "Prose accuracy of the new paragraphs is checked by the independent review in plan 51-02"

duration: 28min
completed: 2026-11-07
status: complete
---

# Phase 51 Plan 01: Merge-in, version bump, CHANGELOG audit and FORK-DELTA final pass Summary

**sync/v1.7.0 now holds the published gg8 merge by a tree-neutral merge commit (tail gate PASS), VERSION reads v1.7.0_gg9 with its anchors row, the gg9 CHANGELOG section is audited claim by claim against its pins, and FORK-DELTA carries the gg9 numbers measured once; nothing is pushed**

## Performance

- **Duration:** 28 min (the tail gate on the merge took about 20 of them)
- **Started:** 2026-11-07T21:07:18Z
- **Completed:** 2026-11-07T21:36:00Z
- **Tasks:** 3
- **Files modified:** 5

## Merge-in

- **B1:** `74ab0caa4c99ac603607f91bb2395ba2361d23fd`, parents `4814edbe52462b1c6e39268019f5b51a2ea05f58` (L0) and `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e`; its tree equals L0's (`git diff --quiet B1^1 B1` exits 0; `git merge-tree --write-tree` first line equalled `HEAD^{tree}`, `5ae0c4aa...`).
- **The commit that came in:** exactly one, `3f09b98d` (`Merge sync/v1.7.0: release v1.7.0_gg8`), which changes no file. Origin `custom_build` read `3f09b98d` before and after `git fetch origin`; origin heads are `custom_build` and `main` only; no `sync/*` or `scratch/*` head, no release tag, no open pull request. Left count `1 56` before, `0 57` after; `git merge-base --is-ancestor origin/custom_build sync/v1.7.0` succeeds.
- **Tag:** `pre-v1.7.0_gg9`, lightweight, local, on `3f09b98d`; absent on origin; no `v1.7.0_gg9` tag anywhere.
- **Baseline pipe for v1.7.0_gg9:** `v1.7.0_gg7` before the merge, `v1.7.0_gg8` after the merge and after the bump.
- **Tail gate** (alone, `PRE_TAG=pre-v1.7.0_gg8`, explicit SHA `74ab0caa...`, about 20 minutes): `invariants: provenance_paths=11 anchor_commits=341 anchor_rows=225 marker_commits=359 anchor_exempt=0 result=PASS`, exit 0.
- Upstream is unchanged: `main` at `83808df9`, newest tag `v1.7.0`, pull requests 861, 855, 854 open and 788 closed unmerged, issue #870 still open with no comment.

## Version

- **Bump commit:** `e286ee171f0b4906797783495c4ee6060da38793`, exactly `.planning/scripts/fork-anchors.txt` and `VERSION` (1 insertion and 1 deletion each), made by `python3 -I .github/scripts/bump_version.py gg` after a scratch rehearsal gave the same result.
- **Generated constant** after `clean generateVersionFile`: `public static final String ARTIFACT_VERSION = "v1.7.0_gg9";`.
- Anchors mirror `rows=225 bad=0`; the four Docker-free guard classes ran 87 tests with 0 failures (`BumpVersionScriptUnitTest` 52, `BaselineTagScriptUnitTest` 19, `MBeanNameUnitTest` 11, `ClientEndpointAndOptionsPinUnitTest` 5), no JVM crash.

## Documents

- **CHANGELOG** (commit `e9fb369f`): heading `# 1.7.0_gg9, Unreleased`; claim audit of 23 claims, 16 pinned and 7 derived (table in E-03). Three closing sentences corrected: the #870 bullet now says what `DebeziumRecordConvertorTest` pins and that the failover and Rollback statements are not pinned; the `close(partitions)` bullet says its Known Issues reference is a note, not a pinned claim; the help-text bullet excepts the parenthetical default of 0. Released sections byte-identical to the gg8 tag copy; identifier scan `hits=0`; no release-identity bullet (identity pin grep `0 0`).
- **FORK-DELTA** (commit `7830d154`), measured once and equal to the planning values: wider scope `366 48361 1288`, `src/main` `44 3656 349`; since gg8 wider `6 384 34`, `src/main` `3 80 18`, `src/test` `3 304 16`, the other scopes empty; per file `DebeziumRecordConvertor` 68/11, `ClickHouseSinkConfig` 4/2, `ClickHouseSinkTask` 8/5; recount `identical=29 import_only=14 modified=20 new=10 differ=44` (gg8: `30/14/19/10/43`). Gate totals for plan 51-03's equality checks: `testUnit` 2352 tests with 2 skipped, suite 2955 tests with the 18 named skips, 225 anchor rows. Identifier scan stays at `ids: hits=660`, `unresolved=0`.
- For plan 51-02's brief: the reviewer reads the CHANGELOG claim audit in E-03, the new FORK-DELTA paragraphs (gg8-to-gg9, recount, gate totals, gg9 release paragraph) and the corrected test-tree row.

## Task Commits

1. **Task 1 (tracer): merge-in, tag, tail gate, bump** - `74ab0caa` (merge), `d7b74d9b` (E-01), `e286ee17` (bump), `9c53f751` (E-02)
2. **Task 2: CHANGELOG audit** - `e9fb369f`, evidence `c4de1ace` (E-03)
3. **Task 3: FORK-DELTA final pass** - `7830d154`, evidence `9d998ff0` (E-04)

**Plan metadata:** the commit that follows this file (summary, STATE.md, ROADMAP.md).

## Files Created/Modified

- `.planning/phases/51-review-release-publication/51-COMMAND-EVIDENCE.md` - header, index of 18 rows, E-01 to E-04
- `VERSION`, `.planning/scripts/fork-anchors.txt` - the bump
- `CHANGELOG.md` - audited 1.7.0_gg9 section
- `docs/FORK-DELTA.md` - final gg9 pass

## Decisions Made

- The #870 closing sentence names the fallback to the GTID sequence and to `source.pos` instead of "the previous rules", so it claims no more than its pins prove.
- No release-identity bullet in the CHANGELOG (PL-6): the claim is checked by the generated constant, not pinned by a test.
- Commit authorization recorded in E-01 as the user's answer "Yes, commit locally (Recommended)" to the orchestrator on 2026-11-07, as the orchestrator reported it in the executor prompt.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] FORK-DELTA test-tree row stale by one file**
- **Found during:** Task 3 (the plan's "leave the test-tree row unless its basis shows a change" check)
- **Issue:** of the 143 test-tree files upstream added or changed between `v1.2.9` and `v1.7.0`, 115 were byte-identical at the gg8 tag but 114 are at HEAD, because `DebeziumRecordConvertorTest` now differs; the row read 115 and 28.
- **Fix:** the row reads 114 byte-identical and 29 that differ, and lists `DebeziumRecordConvertorTest` among the last seven.
- **Files modified:** `docs/FORK-DELTA.md`
- **Verification:** P51-01-T3-OK; identifier scan still 660 hits, no unresolved path
- **Committed in:** `7830d154`

---

**Total deviations:** 1 auto-fixed (1 bug in a document)
**Impact on plan:** documentation accuracy only; no source, test or build file touched.

## Issues Encountered

None. Every measured value equalled its planning value, no JVM crash occurred, each Gradle run finished on its first attempt, and no STOP rule fired.

## Known Stubs

None. No stub patterns in the files created or modified.

## User Setup Required

None - no external service configuration required.

## Next Phase Readiness

- Ready for plan 51-02 (orchestrator-only independent review). The freeze rule starts at the E-07 commit; the CHANGELOG date commit and everything that writes to origin stay with the orchestrator, on the user's word.
- Working tree: only the unstaged `.planning/state.json` is dirty, as at plan time.

## Self-Check: PASSED

All five created or modified files exist; commits `74ab0caa`, `d7b74d9b`, `e286ee17`, `9c53f751`, `e9fb369f`, `c4de1ace`, `7830d154` and `9d998ff0` are ancestors of HEAD; `pre-v1.7.0_gg9` resolves to `3f09b98d`; P51-01-T1-OK, P51-01-T2-OK and P51-01-T3-OK printed on the committed tip.

---
*Phase: 51-review-release-publication*
*Completed: 2026-11-07*

---
phase: 51-review-release-publication
plan: "03"
subsystem: release
tags: [release, allow-list, confluent-archive, tail-gate, testUnit, integrationTest, REL-02]

requires:
  - phase: 51-review-release-publication
    provides: plan 51-01 release tip (merge-in, bump, CHANGELOG, FORK-DELTA) and plan 51-02 frozen documents (E-07)
provides:
  - the v1.7.0_gg9 Confluent archive allow-list (8 exact rows), generated last from the final tree, proven in both polarities
  - gated head c931eac48954b827af66fdee08c24a44fec50154 with the tail gate PASS (anchor_rows=225)
  - Docker-free testUnit green (2352 tests, 2 skipped), full suite green on latest x V2 (2955 tests, 18 skipped), integrationTest green on -PjavaVersion=21
  - evidence E-08 to E-11 and the go decision
affects: [51-04]

actuals:
  tokens: 4947
  tasks: 3
  commits: 5
plan_head_before: 9e09a2f3aab2134698f1c99160b0f4d8f07a1382
plan_head_after: 194345d7304cfcb542d188b707149cdcba1d3be6

tech-stack:
  added: []
  patterns:
    - "allow-list rows derived by owner from a comment-only compare of two clean-export archive builds, never copied from the previous release's list"

key-files:
  created:
    - .planning/scripts/confluent-archive-allowlist-v1.7.0_gg9.txt
  modified:
    - .planning/phases/51-review-release-publication/51-COMMAND-EVIDENCE.md

key-decisions:
  - "The allow-list has 8 rows, not the 7 the research projected: DebeziumRecordConvertor$1.class (the synthetic enum switch map) differs only in its line number table (javap: line 150 against 155), an inner class of a changed connector class that the gg8 list also carried as an exact row"
  - "integrationTest is recorded green on the second attempt (-PjavaVersion=21); the first attempt on the default OpenJ9 17 toolchain failed at once with JVMCFRE199E bad major version 65, an environment result"
  - "The ExactlyOnceTest skips (8 cases, assumeTrue(isCluster || isCloud) in a BeforeAll) are recorded as assumption skips on a standalone ClickHouse, not as failures, and are put to the user as a bundle item"

requirements-completed: [REL-02]

coverage:
  - id: D1
    description: "The gg9 allow-list exists, is derived from the final tree against the gg8 tag's own rebuild, passes the local compare (RESULT: PASS, no UNALLOWED or STALE-ROW), and fails as designed under three mutations"
    requirement: "REL-02"
    verification:
      - kind: other
        ref: "P51-03-T1-OK (51-03-PLAN.md Task 1 verify); compare_confluent_archives.py exit 0 RESULT: PASS; mutations exit 1, 1, 2"
        status: pass
      - kind: unit
        ref: "CompareConfluentArchivesScriptUnitTest 58, ReleaseWorkflowGuardUnitTest 38, AllowListWildcardRuleUnitTest 14 (Docker unreachable, 0 failures)"
        status: pass
    human_judgment: false
  - id: D2
    description: "Docker-free gates hold on the gated head: tail gate once (anchor_rows=225, result=PASS), clean generated constant v1.7.0_gg9, testUnit 2352 tests 0 failures 2 skipped with Docker unreachable, scope equals the frozen documents plus the allow-list, origin untouched"
    requirement: "REL-02"
    verification:
      - kind: other
        ref: "P51-03-T2-OK (51-03-PLAN.md Task 2 verify); tail-gate.log tg_exit=0"
        status: pass
    human_judgment: false
  - id: D3
    description: "One cache-busted full suite on latest x V2 (image 26.10.3.7 at the Phase 50 digest, stable) is green with 2955 tests and the 18 named skips; the #870 pins are among the passing cases"
    requirement: "REL-02"
    verification:
      - kind: integration
        ref: "./gradlew test --rerun with CLICKHOUSE_VERSION=latest CLIENT_VERSION=V2; P51-03-T3-OK"
        status: pass
    human_judgment: false
  - id: D4
    description: "integrationTest on latest x V2 is green (55 passing cases, 0 failures, 0 errors) on -PjavaVersion=21; the go decision is go"
    requirement: "REL-02"
    verification:
      - kind: integration
        ref: "./gradlew integrationTest -PjavaVersion=21; E-11 go_decision go; P51-03-T3-OK"
        status: pass
    human_judgment: true
    rationale: "The JVM choice (default OpenJ9 17 cannot run integrationTest, Java 21 can) and the 8 cluster-only ExactlyOnceTest cases that skip on a standalone ClickHouse are for the user to accept in the approval bundle"

duration: 70min
completed: 2026-11-07
status: complete
---

# Phase 51 Plan 03: Allow-list and gates on the frozen tip Summary

**The gg9 Confluent archive allow-list (8 exact rows, generated last from the final tree) passes the local archive compare in both polarities, and the frozen tip is green on the tail gate (anchor_rows=225), Docker-free testUnit (2352), the full latest x V2 suite (2955) and integrationTest (55 cases, on Java 21); nothing is pushed**

## Performance

- **Duration:** about 70 min (start time was not recorded at the start; the tail gate took 20 min, integrationTest 31 min)
- **Started:** about 2026-11-07T21:45Z
- **Completed:** 2026-11-07T22:55Z
- **Tasks:** 3
- **Files modified:** 2

## Gated head

- **GH:** `c931eac48954b827af66fdee08c24a44fec50154` (the head of the E-08 evidence commit, every later gate and plan 51-04 name it). Freeze facts, all measured in E-09: the non-`.planning` paths changed since L0 are exactly `CHANGELOG.md; VERSION; docs/FORK-DELTA.md`, the `.planning/scripts` paths exactly the allow-list and `fork-anchors.txt`, no archive input changed since the E-07 freeze commit `0c1e8362`, `last_non_planning_commit` `9f719530`.
- **Allow-list commit:** `7138c53ed6aa6f747807712ac2d598c474cf752c`, exactly one file, 8 rows, no wildcard row, line 1 names `.github/scripts/compare_confluent_archives.py`. Archives: baseline rebuilt from a clean export of tag `v1.7.0_gg8` with that tag's own wrapper, candidate from a clean export of the tip, each with 7935 inner entries. Comment-only compare: `files-a 7515 files-b 7515 only-a 0 only-b 0 changed 8 same 7507`; with the list: exit 0, `RESULT: PASS`, release summary `exit 0, 0 unallowed, 0 stale rows`. Mutations: stale row exit 1 `STALE-ROW`, deleted `Version.class` row exit 1 `UNALLOWED`, `*.class` row exit 2.
- **Tail gate** (once, alone, `PRE_TAG=pre-v1.7.0_gg8`, range `12e2cf17..c931eac4`, 21 min, swap near 96 percent): `invariants: provenance_paths=11 anchor_commits=359 anchor_rows=225 marker_commits=377 anchor_exempt=0 result=PASS`, `tg_exit=0`.
- Origin: `custom_build` still `3f09b98d`, no `v1.7.0_gg9` or `pre-v1.7.0_gg9` tag, no `sync/*` or `scratch/*` head, no open pull request, upstream newest tag `v1.7.0`.

## Gates

- **testUnit** (Docker proven unreachable with `DOCKER_HOST=unix:///nonexistent.sock`, cache-busted, default toolchain): 2352 tests, 0 failures, 0 errors, 2 skipped, 107 XML files, 50 s; pin classes 32 (`InsertTimeoutHelpTextPinUnitTest`), 14 (`ClickHouseSinkTaskStopUnitTest`), 37 (`DebeziumRecordConvertorTest`). The generated constant after `clean generateVersionFile` reads `v1.7.0_gg9`. Equal to E-04's totals.
- **Full suite** (`--rerun`, `latest` x V2, default toolchain): 2955 tests, 0 failures, 0 errors, 18 skipped (`OK skips: named=7 state_mismatch_cases=11 unexpected=0`), 156 XML files, `BUILD SUCCESSFUL in 2m 46s`. ClickHouse `26.10.3.7`, digest `sha256:739e099abd1157390960a59e4532d21781d8fde57e6e4151cb920ea02c30b1ce` equal before and after and equal to Phase 50's. The three #870 name groups 6 + 8 + 1 = 15, close(partitions) pins 14, help-text pins 32. No crash file, no re-run.
- **integrationTest** (`latest` x V2): attempt 1 on the default toolchain ended in 11 s with `JVMCFRE199E bad major version 65.0 of class=java/lang/Object, the maximum supported major version is 61.0` (environment); attempt 2 with `-PjavaVersion=21` (Homebrew OpenJDK 21.0.12.1) ran `BUILD SUCCESSFUL in 30m 57s`: XML 64 cases, 55 passed (`ClickHouseSinkConnectorIntegrationTest`), 0 failures, 0 errors, 9 skipped (`ClickHouseCloudTest` 1, `ExactlyOnceTest` 8). Gradle's own summary line reads 56 tests, 55 succeeded, 1 skipped.
- **Go decision:** `go` (E-11 `go_decision: go`).

## Task Commits

1. **Task 1 (tracer): the allow-list** - `7138c53e` (release), evidence `c931eac4` (E-08)
2. **Task 2: Docker-free gates** - evidence `a165e682` (E-09)
3. **Task 3: suite and integrationTest** - `4d2dbb6a` (E-10), `194345d7` (E-11)

**Plan metadata:** the commit that follows this file (summary), then the STATE.md and ROADMAP.md commit.

## Files Created/Modified

- `.planning/scripts/confluent-archive-allowlist-v1.7.0_gg9.txt` - the 8-row allow-list release.yaml reads for `VERSION` `v1.7.0_gg9`
- `.planning/phases/51-review-release-publication/51-COMMAND-EVIDENCE.md` - entries E-08 to E-11, index rows flipped

## Decisions Made

- 8 rows, not 7: the research did not count the synthetic enum switch-map class `DebeziumRecordConvertor$1.class`; it has an owner (the #870 source change), so it got a row; `projection_equal` is recorded `no` with the explanation.
- `integrationTest` result taken from the Java 21 attempt after the default toolchain failed before any case ran, both attempts recorded.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] E-10 timestamp line entered ahead of the clock**
- **Found during:** Task 3 (start of Part B, when `date -u` read 22:21 after the E-10 commit carried `Recorded 2026-11-07T22:22:30Z`)
- **Issue:** the timestamp was estimated instead of read from the clock; evidence text must not carry a time that had not occurred
- **Fix:** the line now reads the clock value of the last measurement (`22:20:40Z`) and says it was corrected; the correction is in the E-11 commit `194345d7`, the only edit to a committed entry, and it touches no measured value
- **Files modified:** `.planning/phases/51-review-release-publication/51-COMMAND-EVIDENCE.md`
- **Verification:** `P51-03-T3-OK`

---

**Total deviations:** 1 auto-fixed (1 bug in evidence text). **Impact on plan:** none on any measured value.

Plan expectations that measured differently, recorded and used, not forced (PL-9): allow-list rows 8 against 7 projected (above); `integrationTest` XML 64 cases with 9 skips against the projected 55 tests with 1 skip, because `ExactlyOnceTest` skips its eight cases on a standalone ClickHouse and the research counted neither those nor the Gradle summary difference.

## Issues Encountered

- `integrationTest` on the default OpenJ9 17 toolchain cannot start its test process (class version 65); the recorded fix is the plan's `-PjavaVersion=21` fallback. The cause beyond the log line was not investigated.
- The `ExactlyOnceTest` cluster cases (8) were skipped, so exactly-once behaviour was not exercised by `integrationTest` in this run; they need `CLICKHOUSE_CLUSTER_NAME` (a cluster), which the plan's `latest` x V2 standalone target does not set.

## Known Stubs

None. This plan adds an allow-list and evidence text only.

## User Setup Required

None - no external service configuration required.

## Handoffs

- **Plan 51-04:** the gated head is `c931eac48954b827af66fdee08c24a44fec50154`; the pushed SHA may differ from it only under `.planning` outside `.planning/scripts` (evidence, summaries, the bundle) plus the one-line CHANGELOG date commit. `last_non_planning_commit` is `9f71953044c5d692053868df6c2d28a989bd80c7`. The allow-list is valid for exactly this archive tree; any change to `src`, `build.gradle.kts`, `gradle`, `README.md`, `LICENSE`, `config` or `VERSION` turns a row into `STALE-ROW`.
- **Bundle questions for the user:** (1) the `integrationTest` JVM: the default OpenJ9 17 cannot run it and Java 21 can, so the green result is on Java 21; (2) the 8 `ExactlyOnceTest` cases skip on a standalone ClickHouse and were not exercised; no failure needs attribution, `it_failure_attribution` is `none`.
- **Not done by design:** nothing was pushed, tagged, dispatched or merged; the release-day archive compare on the runner builds both archives there, and this local result is a rehearsal.

## Next Phase Readiness

Plan 51-04 (approval bundle, handoffs, runbook) is ready; no blocker.

## Self-Check: PASSED

Files found (allow-list, evidence); commits `7138c53e`, `c931eac4`, `a165e682`, `4d2dbb6a`, `194345d7` are ancestors of HEAD; `P51-03-T1-OK`, `P51-03-T2-OK` and `P51-03-T3-OK` printed on the committed tip; no unexpected file deletion; origin `custom_build` reads `3f09b98d`.

---
*Phase: 51-review-release-publication*
*Completed: 2026-11-07*

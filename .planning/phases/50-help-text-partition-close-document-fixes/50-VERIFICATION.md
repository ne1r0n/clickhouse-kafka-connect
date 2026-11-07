---
phase: 50-help-text-partition-close-document-fixes
verified: 2026-11-07T19:30:00Z
status: passed
score: 4/4 must-haves verified
covered_files:
  - ".planning/phases/50-help-text-partition-close-document-fixes/50-01-PLAN.md"
  - ".planning/phases/50-help-text-partition-close-document-fixes/50-01-SUMMARY.md"
  - ".planning/phases/50-help-text-partition-close-document-fixes/50-02-PLAN.md"
  - ".planning/phases/50-help-text-partition-close-document-fixes/50-02-SUMMARY.md"
  - ".planning/phases/50-help-text-partition-close-document-fixes/50-03-PLAN.md"
  - ".planning/phases/50-help-text-partition-close-document-fixes/50-03-SUMMARY.md"
  - ".planning/phases/50-help-text-partition-close-document-fixes/50-04-PLAN.md"
  - ".planning/phases/50-help-text-partition-close-document-fixes/50-04-SUMMARY.md"
  - ".planning/scripts/fork-anchors.txt"
  - "CHANGELOG.md"
  - "docs/FORK-DELTA.md"
  - "src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkConfig.java"
  - "src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTask.java"
  - "src/test/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTaskStopUnitTest.java"
  - "src/test/java/com/clickhouse/kafka/connect/sink/InsertTimeoutHelpTextPinUnitTest.java"
covered_digest: "v4:sha256:46a3f0d8b71a6275a780076d5491fcdb904e5ab6df6aa2e18eab4ef64e1da1b5"
behavior_unverified: 0
overrides_applied: 0
---

# Phase 50: Help Text, Partition Close & Document Fixes Verification Report

**Phase Goal:** An operator who reads the `clickhouseClientInsertTimeoutMs` help text, the CHANGELOG and FORK-DELTA gets statements that match the code (async=false scope of the V2 progress limit, conditional duplicate drop, `close(partitions)` cleanup in a `finally`, #870 described with its upstream reference, gg8 as published, no older planning identifier in the five FORK-DELTA paragraphs).
**Verified:** 2026-11-07
**Status:** passed
**Re-verification:** No, initial verification

## Goal Achievement

### Observable Truths (ROADMAP success criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | Help text states the V2 `async=false` progress clause (TMO-01), names the condition under which a retried batch is dropped (TMO-02); the pin asserts both new clauses and the absence of the old wording; the `ClickHouseSinkConfig` diff is that string only; V1 sentences unchanged | VERIFIED | `git diff 8d7d5d6a HEAD -- src/main` for `ClickHouseSinkConfig.java` is numstat `4 2`, both hunks inside the `clickhouseClientInsertTimeoutMs` documentation string (lines 840-860). Text now reads "On client V2 with async=false (the default), an insert whose batch has been sent ... runs to its natural end" and "ClickHouse drops the retried batch only when the target table keeps a deduplication log: a ReplicatedMergeTree table within replicated_deduplication_window and replicated_deduplication_window_seconds, or a MergeTree table with non_replicated_deduplication_window above 0 (the default is 0 ...)". Pin diff: H5 rewritten, H18, H19, H20 added, two phrases (old progress wording, "and ClickHouse drops duplicates") added to the retired list; nothing removed. No V1 sentence is in the diff. |
| 1a | The token-scope claim in the help text matches the code | VERIFIED | `QueryIdentifier.getDeduplicationToken()` returns null only when `partition == -1` (two-arg constructor); `Processing.doLogic` reaches that constructor (`doInsert(records)`) only when `!exactlyOnce && ignorePartitionsWhenBatching`; every other path builds the five-arg id and `ClickHouseWriter` sets `insert_deduplication_token` when non-null. `async=false` as client default is documented in `ClickHouseWriter.awaitInsertResponse` javadoc. |
| 2 | `ClickHouseSinkTask.close(partitions)`: `deliveryStrategy.close` still runs when `proxySinkTask.onPartitionRemoved` throws, exception reaches caller; Docker-free, no-Mockito pin run red before the fix; fix is its own commit with anchor rows; FORK-DELTA item 13 drops the residual (LIF-01) | VERIFIED | `ClickHouseSinkTask.java:160-172` wraps `onPartitionRemoved` in `try` and runs `deliveryStrategy.close` in `finally`. Pin: seven new cases in `ClickHouseSinkTaskStopUnitTest` (reflection seam, no Mockito, `assertSame` on the thrown exception); junit XML `build/test-results/{test,testUnit}`: 14 tests, 0 failures. Red-first: E-05 records 3 failures (AssertionFailedError) on the unchanged tree, recorded in commit `4c9053f2` before fix commit `9ec75501`; the test SHA256 in E-05 equals the test file in the fix commit. Fix commit holds only `ClickHouseSinkTask.java`, the test and `fork-anchors.txt` (`} finally {` 1 to 2, two new rows). FORK-DELTA item 13 states the fix and no longer lists the residual. This is a behavior-dependent invariant; a passing named behavioral test covers it, so it is VERIFIED rather than presence-only. |
| 3 | Unreleased `1.7.0_gg9` CHANGELOG section and the FORK-DELTA Connector source row describe the MySQL `_version` fix with upstream #870 and its pin, including the rollback consequence; neither names the quick task; `DebeziumRecordConvertorTest` passes Docker-free (FIX-01) | VERIFIED | `CHANGELOG.md` heads with `# 1.7.0_gg9, Unreleased`; the first Bug Fixes bullet states the `(binlog file sequence << 40) \| source.pos` rule, applies to `debeziumCDCEnabled=true` MySQL, cites "upstream issue #870", states "after a rollback of the jar later events lose to rows written with a `_version` at or above 2^40", and "Pinned by `DebeziumRecordConvertorTest`". FORK-DELTA line 69 carries the same, with "upstream issue #870". `grep 2v4\|261107` over CHANGELOG.md and FORK-DELTA.md: 0 hits. E-08: `DebeziumRecordConvertorTest` 37 tests, 0 failures with `DOCKER_HOST=unix:///nonexistent.sock`; junit XML in `build/test-results` shows 37/0/0. |
| 4 | FORK-DELTA line 5 and the release-history paragraph describe `v1.7.0_gg8` as published (2026-11-06, `3f09b98d`); gg9 wording stays true after the push (no "not yet published", no own SHA); the identifier scan finds none of the five older identifiers and no new one (DOC-01, DOC-02) | VERIFIED (scoped by decision A-1) | Line 5 reads "`v1.7.0_gg8`, published on 2026-11-06 at the `--no-ff` merge `3f09b98d` on `custom_build`"; line 319 likewise. gg9 appears as "(the tree that `VERSION` names at the merge)" and a paragraph at line 321 with no SHA and no future tense; grep for "not yet published", "will be published" and similar found nothing. Frozen scan `49-id-scan.py`: base 739 hits (130 lines) to HEAD 660 hits (125 lines); the five changed paragraphs (rows 48, 55, items 13, 14, 17) went 7/14/10/38/10 to 0 hits; every other changed line (5, 39, 69, 321) has no new hit and line 39 keeps its original 3; no other line's identifiers changed. |

**Score:** 4/4 truths verified (0 present, behavior-unverified)

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `ClickHouseSinkConfig.java` | corrected help text only | VERIFIED | numstat 4/2, one string |
| `ClickHouseSinkTask.java` | `try`/`finally` in `close` | VERIFIED | numstat 8/5, only `close(Collection)` |
| `InsertTimeoutHelpTextPinUnitTest.java` | H5/H18/H19/H20 plus 2 retired phrases | VERIFIED | 32 tests, 0 failures; red run 6 failures at B0 text |
| `ClickHouseSinkTaskStopUnitTest.java` | 7 close cases, no Mockito | VERIFIED | 14 tests, 0 failures; no `Mockito`/`mock(` hits |
| `.planning/scripts/fork-anchors.txt` | 5 new rows, one count 1 to 2 | VERIFIED | `50-evidence-check.py anchors ... --rows 225` prints `rows=225 bad=0` |
| `CHANGELOG.md`, `docs/FORK-DELTA.md` | gg9 section, gg8 published, ids removed | VERIFIED | see truths 3 and 4 |
| `50-COMMAND-EVIDENCE.md` | E-01..E-10, all pass | VERIFIED | index rows all `pass` |

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|-----|--------|---------|
| `InsertTimeoutHelpTextPinUnitTest` | `CLICKHOUSE_CLIENT_INSERT_TIMEOUT_MS` documentation | `documentation.contains(phrase)` | WIRED | green against the edited string |
| `close(partitions)` test | `ClickHouseSinkTask.close` | reflection-set `proxySinkTask`/`deliveryStrategy` | WIRED | red on B0, green on fix |
| `fork-anchors.txt` rows | source text | mirror script | WIRED | rows=225 bad=0 |

### Data-Flow Trace (Level 4)

Not applicable: no rendered dynamic data; the artifacts are a documentation string, a control-flow fix and documents.

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Anchors mirror holds at 225 rows | `python3 -I 50-evidence-check.py anchors .planning/scripts/fork-anchors.txt --rows 225` | `rows=225 bad=0` | PASS |
| Pin, close and Debezium suites green | junit XML under `build/test-results/{test,testUnit}` (Gradle not re-run) | 32/0, 14/0, 37/0 (tests/failures) | PASS |
| Red-first test bytes equal fix-commit test bytes | `shasum -a 256` of the test files at `6e090828` and `9ec75501` against E-02 and E-05 | `660e65aa...` and `5912f4fb...` match | PASS |
| Identifier scan | `49-id-scan.py HEAD docs/FORK-DELTA.md` | `hits=660`; per-line comparison with base as in truth 4 | PASS |
| Gate evidence | E-09 | testUnit 2352/0 failures/2 skips; suite 2955/0 failures/18 skips (named 7 + state-mismatch 11, unexpected 0) | PASS (from evidence, not re-run) |

### Probe Execution

Step 7c: SKIPPED. The plans declare no probe scripts.

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|-------------|-------------|-------------|--------|----------|
| TMO-01 | 50-01 | progress-after-send limit with `async=false` scope | SATISFIED | truth 1 |
| TMO-02 | 50-01 | duplicate-drop condition; test pins both clauses | SATISFIED | truth 1, 1a |
| LIF-01 | 50-02 | `close(partitions)` cleanup in `finally`, Docker-free pin | SATISFIED | truth 2 |
| FIX-01 | 50-03 | #870 fix in CHANGELOG and FORK-DELTA, pin passes | SATISFIED | truth 3 |
| DOC-01 | 50-03 | gg8 as published, gg9 wording accurate | SATISFIED | truth 4 |
| DOC-02 | 50-03 (and 50-02 for item 13) | five FORK-DELTA lines without older identifiers | SATISFIED (five paragraphs, decision A-1) | truth 4 |

All six IDs appear in PLAN frontmatter and are marked Complete in REQUIREMENTS.md. No orphaned Phase 50 requirement.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| `ClickHouseSinkTask.java` / `FORK-DELTA.md` item 13 | 160-172 | both steps throw: the removal's exception is replaced by the strategy's | Warning (known, WR-03, deferred) | Documented as "not pinned"; out of scope per ROADMAP note (`keepFirst` backlog). Does not contradict SC 2, which covers the single-throw case. |
| `ClickHouseSinkConfig.java` | 843-845 | "only when" engine condition names ReplicatedMergeTree and MergeTree only | Warning (known, WR-01, deferred) | Not verified for ClickHouse Cloud `SharedMergeTree` or other family members. The text matches the fork's own `DedupTokenRetryLiveTest` measurements and satisfies SC 1. |
| `docs/FORK-DELTA.md` | whole file | 660 remaining planning-identifier hits outside the five paragraphs | Warning (known, WR-02, deferred) | SC 4 is read as the five paragraphs under user-confirmed decision A-1; no new identifier was introduced. |
| `VERSION` | 1 | still `v1.7.0_gg8` | Info (known, IN-01, deferred) | Release step of Phase 51; FORK-DELTA row 75 ("`VERSION` reads `v1.7.0_gg8`") is true now. |

No `TBD`/`FIXME`/`XXX` markers were added in the phase's `src` diff. `git diff 8d7d5d6a HEAD --stat -- build.gradle.kts gradle .github` is empty, and `Processing.java` and `KeeperStateProvider.java` are untouched.

### Human Verification Required

None required by this verification. The one open question (WR-01, ClickHouse Cloud behavior for the dedup wording) was deferred by the user in `50-REVIEW-DISPOSITION.md` with the re-open trigger "Cloud measurement or a report from a Cloud deployment".

### Gaps Summary

No gaps. All four ROADMAP success criteria and all six requirement IDs hold against the code and documents at HEAD `20bf0433`. `src/main` carries exactly the two permitted changes (the help-text string and the `close(partitions)` `try`/`finally`). The security review (`50-SECURITY.md`) reads `threats_open: 0`. The remaining items are the user-deferred review findings above.

---

_Verified: 2026-11-07T19:30:00Z_
_Verifier: Claude (gsd-verifier)_

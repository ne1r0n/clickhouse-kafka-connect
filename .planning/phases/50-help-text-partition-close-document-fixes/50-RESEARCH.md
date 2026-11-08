# Phase 50: Help Text, Partition Close & Document Fixes - Research

**Researched:** 2026-11-07
**Domain:** Kafka Connect sink-task lifecycle (one `try`/`finally`), a `ConfigDef` documentation string and its pin, and the fork's maintainer documents (CHANGELOG, FORK-DELTA) with their mechanical gates (id scan, fork-anchors invariant)
**Confidence:** HIGH for the code seams, the help-text facts and the gate commands (each read or run this session). MEDIUM for the DOC-02 acceptance reading (Open Question 1 needs the user).

<user_constraints>
## User Constraints (from CONTEXT.md)

No `50-CONTEXT.md` exists (`skip_discuss: true` in `.planning/config.json`). The binding scope is the ROADMAP "### Phase 50" section and the orchestrator's instructions, copied here.

### Locked Decisions
- Requirement IDs: TMO-01, TMO-02, LIF-01, FIX-01, DOC-01, DOC-02.
- `ClickHouseSinkConfig` and `ClickHouseSinkTask` are high-risk files (AGENTS.md). "Any diff beyond the help text string and the `close(partitions)` `try`/`finally` stops for a user decision."
- "TMO-01 rewrites one required-phrase row of the help-text pin, and its old wording moves to the retired list, so no assertion is lost. Any other assertion change stops for the user."
- "No client V1 work." The client V1 sentences of the help text stay unchanged. The `ClickHouseSinkConfig` diff is the one documentation string and nothing else.
- "Each code change is its own commit and revert unit." The `close(partitions)` fix is its own commit with its anchor rows. FORK-DELTA item 13 no longer lists the residual.
- This is the only phase of the milestone that may edit `src/`, tests, `build.gradle.kts`, `gradle/` or `.github/`.
- The pin for `close(partitions)` uses no Mockito, runs with Docker unreachable, and was run red on the unchanged tree with the result recorded before the fix.
- The `keepFirst` idiom (second exception masks the first when both steps throw) "stays out of scope".
- Nothing is pushed. No commit by the researcher. `VERSION` is not bumped (Phase 51's REL-01 does it with `bump_version.py`).
- Phase gate: cache-busted `testUnit` with Docker unreachable, one `--rerun` full suite on `latest` x V2 with the 18 named skips, the anchors invariant with the count changed in the same commit as its rows.
- Before planning: read `origin/custom_build` with a read-only `git fetch` and record whether it moved past `3f09b98d`.

### Claude's Discretion
- Exact replacement help-text wording (proposed in this document), pin design, plan/commit split, and the wording of the CHANGELOG section and the FORK-DELTA edits, inside the constraints above.

### Deferred Ideas (OUT OF SCOPE)
- The `keepFirst` idiom in `stop()` and `close()`, the first-put matrix through `putDirect`, the JSON route wrapping of non-Jackson `IOException`s, backlog P1-P16, the Confluent `7.9.1-ccs` question (REQUIREMENTS.md "Future Requirements"; "Out of Scope").
- Anything about client V1; new connector features; the red upstream-inherited nightly on `main`.
- The FORK-DELTA JSON-route row's missing "which tree the 8-shape probe ran on" (named in the gg8 audit, not in any gg9 requirement).
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| TMO-01 | Help text states the progress-after-send limit together with its `async=false` scope | Current wording read at `ClickHouseSinkConfig.java:858` has no `async=false`; proposed replacement and the H5 pin row rewrite below; evidence `ClickHouseWriter.java:1975-1976` javadoc and `InsertWriteStallBoundPinUnitTest#progressStreamingV2InsertRunsPastTheBoundOnceTheBodyIsSent` |
| TMO-02 | Help text no longer says ClickHouse drops duplicates unconditionally; states the condition; a test pins both clauses | Condition settled from the ClickHouse guide plus `DedupTokenRetryLiveTest` (8 live cases green this session on 26.10.3.7); proposed wording, new pin rows H18/H19 and retired rows below |
| LIF-01 | `close(partitions)` reaches its cleanup in a `finally` when an earlier step throws, pinned Docker-free | Seam read at `ClickHouseSinkTask.java:160-169`; reflection seam of `ClickHouseSinkTaskStopUnitTest`; pin design, anchor row changes, FORK-DELTA lines 39 and 251 |
| FIX-01 | #870 fix described in CHANGELOG and FORK-DELTA with upstream reference, pins pass | FORK-DELTA row already exists (line 69) but names the quick task (must go); CHANGELOG has no gg9 section; `DebeziumRecordConvertorTest` 37/37 green with Docker unreachable |
| DOC-01 | FORK-DELTA lines 5 and 318 and INT-9 wording describe gg8 as published and gg9 accurately | At HEAD the paragraph is line 319 and is already past tense; line 5 still has one `will be created`; gg9 wording absent |
| DOC-02 | Five FORK-DELTA lines with older identifiers reworded without them | Five lines located (HEAD 48, 55, 251, 253, 259) by blame and by the T-49-04 commits; scan of the whole file reads 739 hits, so acceptance must be scoped (Open Question 1) |
</phase_requirements>

## Summary

All three Research-flag items are settled with evidence. (1) The duplicate condition is documented by ClickHouse and measured by the fork: a retried batch under the same `insert_deduplication_token` is dropped only when the target table keeps a deduplication log: a Replicated\*MergeTree table within its window, or a MergeTree table whose `non_replicated_deduplication_window` is above 0 (default 0). The token is also sent outside exactly-once mode (every path through `Processing.doLogic` except `exactlyOnce=false` with `ignorePartitionsWhenBatching=true`), read from the code and measured by the live `D-14` cases, which passed again this session. (2) The "five lines" are FORK-DELTA lines 48, 55, 251, 253 and 259 at HEAD (the five paragraphs that `07a83cc7`, `003eb385`, `63f6293e`, `ff52fe11` and `a5cb80cb` rewrote). The frozen gg8 `49-id-scan.py` reads **739 hits over the whole file**, 79 of them in those five lines, so "FORK-DELTA carries no older planning identifier" cannot mean a zero scan of the whole file; the planner needs the scoped acceptance test in Open Question 1. (3) `close(partitions)` is pinned by adding cases to the existing reflection seam: a `StateProvider` subclass whose `onPartitionRemoved` throws, set into the `ProxySinkTask` by reflection, plus the shipped buffered strategies as the observable cleanup.

Two facts the ROADMAP did not have: at HEAD FORK-DELTA line 5 and the release paragraph (now line 319) were already rewritten by the milestone-close commit `01ee8893`, so DOC-01 is smaller than the ROADMAP says (one remaining `will be created` plus the new gg9 wording); and FORK-DELTA line 39 counts "five" residuals of Known cost 13, one of which is the `close(partitions)` residual, so it must change in the same docs pass as item 13. Also, FORK-DELTA row 69 (the #870 row) names "quick task `261107-2v4`", which success criterion 3 forbids.

`origin/custom_build` was fetched read-only: it is still `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e` (`Merge sync/v1.7.0: release v1.7.0_gg8`), so no Dependabot or other commit came in. `git rev-list --left-right --count origin/custom_build...sync/v1.7.0` now reads `1 23` (the ROADMAP's `1 22` plus the ROADMAP commit itself).

**Primary recommendation:** Ship three code/test commits and one docs pass in this order: (1) help text + pin + anchor rows, (2) `close()` `try`/`finally` + pin cases + anchor rows, (3) CHANGELOG `1.7.0_gg9, Unreleased` section and FORK-DELTA edits (lines 5, 39, 69, 251, new gg9 paragraph, and the five-line DOC-02 rewrite), (4) the phase gate. Take the DOC-02 acceptance reading to the user before the docs plan runs.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Help text of `clickhouseClientInsertTimeoutMs` | Connector configuration surface (`ConfigDef` in `ClickHouseSinkConfig`) | Kafka Connect REST/worker docs render it | A documentation string only; no behaviour; pinned by a Docker-free unit test |
| Partition-close cleanup | Sink task (`ClickHouseSinkTask.close`) | Delivery strategy (`DeliveryStrategy.close`), state provider (`onPartitionRemoved`) | The task orders the two steps; each strategy owns its buffer cleanup |
| Dedup of a retried batch | ClickHouse server (table's deduplication log) | Connector sends `insert_deduplication_token` (`QueryIdentifier`) | The server decides by token and table setting; the connector only supplies the token |
| Maintainer documents | Repository docs (`CHANGELOG.md`, `docs/FORK-DELTA.md`) | `.planning/scripts/fork-anchors.txt` (gate) | Docs describe what pins prove; anchors fail a sync that drops a patch |

## Standard Stack

No new library, no new Gradle plugin, no version change. The phase uses what the repo already has.

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| JUnit Jupiter (+ params) | repo catalog (5.11.x per `.claude/CLAUDE.md`) | The pins | Every sibling pin uses it |
| Kafka Connect API | compiled 4.x | `SinkTask.close`, `ConfigDef` | Existing |
| Gradle wrapper | 9.8.2 `[VERIFIED: gradle/wrapper/gradle-wrapper.properties]` `distributionUrl=https\://services.gradle.org/distributions/gradle-9.8.2-bin.zip` | `testUnit`, `test` with `--rerun` | `--rerun` is how gg8 cache-busted every gate |

### Supporting (tooling already in the repo)
| Tool | Purpose | When to Use |
|------|---------|-------------|
| `.planning/milestones/v1.7.0_gg8-phases/49-release-publication/49-id-scan.py` | Planning-identifier scan of a committed document (`git show REV:DOC`) | DOC-02 and criterion 3/4 checks; run `python3 -I` |
| `.planning/scripts/verify-merge-invariants.sh` + `.planning/scripts/fork-anchors.txt` | Anchors invariant | After every commit that touches an anchored line |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Mockito for the `close()` pin | Reflection seam + hand-written stubs | Mockito inline mocking intermittently crashes the OpenJ9 test JVM (repo memory); the seam is mandated by the ROADMAP |

**Installation:** none.

## Package Legitimacy Audit

No external package is installed or changed by this phase, so the gate is not applicable. (`gsd_run query package-legitimacy check` was not run: there are no names to check.)

**Packages removed due to [SLOP] verdict:** none
**Packages flagged as suspicious [SUS]:** none

## Architecture Patterns

### Change Flow (what moves, in which order)

```
ClickHouse docs + DedupTokenRetryLiveTest ──► help-text wording (TMO-01/02)
                                                   │
 InsertTimeoutHelpTextPinUnitTest (edit first, RED) ──► ClickHouseSinkConfig string (GREEN) ──► anchors rows ──► COMMIT A
                                                                                                        
 ClickHouseSinkTaskStopUnitTest cases (RED on unchanged tree, recorded) ──► ClickHouseSinkTask.close try/finally (GREEN)
        ──► fork-anchors.txt: `} finally {` 1 -> 2 + new rows (same commit) ──► COMMIT B

 COMMIT A + B ──► CHANGELOG `# 1.7.0_gg9, Unreleased` + FORK-DELTA (lines 5, 39, 69, 251, 253, 48, 55, 259, new gg9 paragraph) ──► COMMIT C (docs)

 PHASE GATE: testUnit --rerun (Docker unreachable) ─ full suite --rerun latest x V2 ─ anchors invariant ─ id scans
```

### Recommended Project Structure
```
src/main/java/.../sink/ClickHouseSinkConfig.java        # one documentation string (lines 841-872 region)
src/main/java/.../sink/ClickHouseSinkTask.java          # close(): try/finally only
src/test/java/.../sink/InsertTimeoutHelpTextPinUnitTest.java   # H5 rewritten, rows added, retired list extended
src/test/java/.../sink/ClickHouseSinkTaskStopUnitTest.java     # cases added (or a sibling class; Open Question 4)
.planning/scripts/fork-anchors.txt                      # rows land in the commit that changes the code
CHANGELOG.md, docs/FORK-DELTA.md                        # docs commit
```

### Pattern 1: `close()` mirrors the shape `stop()` already has
**What:** `stop()` runs the strategy step in a `try` and the proxy step in the `finally`. `close()` gets the same shape with the two steps in the existing order (proxy removal first, strategy close in the `finally`).
**Current code (read this session)** `[VERIFIED: src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTask.java:160-169, 179-194]`:
```java
    @Override
    public void close(Collection<TopicPartition> partitions) {
        LOGGER.debug("close: {}", partitions);
        if (proxySinkTask != null) {
            proxySinkTask.onPartitionRemoved(partitions);
        }
        if (deliveryStrategy != null) {
            deliveryStrategy.close(partitions);
        }
    }
```
**Proposed (the only allowed diff in this file):**
```java
    @Override
    public void close(Collection<TopicPartition> partitions) {
        LOGGER.debug("close: {}", partitions);
        try {
            if (proxySinkTask != null) {
                proxySinkTask.onPartitionRemoved(partitions);
            }
        } finally {
            if (deliveryStrategy != null) {
                deliveryStrategy.close(partitions);
            }
        }
    }
```
No `catch`, no suppressed-exception handling: the first step's exception still reaches the caller. If both steps throw, the `finally`'s exception replaces the first (Java semantics); that is the out-of-scope `keepFirst` item and must not be claimed or pinned.

### Pattern 2: The reflection seam of `ClickHouseSinkTaskStopUnitTest`
**What:** The class builds a started `ProxySinkTask` over a `CountingDBWriter extends InMemoryDBWriter`, sets the task's private `proxySinkTask` and `deliveryStrategy` fields by reflection, and implements the package-private `DeliveryStrategy` with a stub. Quoted from the file as read `[VERIFIED: ClickHouseSinkTaskStopUnitTest.java:40-44, 126-134, 154-156, 178-186]`:
```java
    private static final String PROXY_SINK_TASK_FIELD = "proxySinkTask";
    private static final String DELIVERY_STRATEGY_FIELD = "deliveryStrategy";
    private static final String STATE_PROVIDER_FIELD = "stateProvider";
    ...
    private static final class CountingStateProvider extends InMemoryState {
        private int closeCalls = 0;
        @Override
        public void close() { closeCalls++; }
    }
    ...
        void useStrategy(DeliveryStrategy strategy) { setField(task, DELIVERY_STRATEGY_FIELD, strategy); }
```
`ProxySinkTask.onPartitionRemoved` is `stateProvider.onPartitionRemoved(partitions)` `[VERIFIED: ProxySinkTask.java:172-174]`, and `BaseStateProviderImpl.onPartitionRemoved` is a public non-final method `[VERIFIED: BaseStateProviderImpl.java:33-35]`, so a throwing `InMemoryState` subclass injected through the existing `STATE_PROVIDER_FIELD` reflection is the whole seam: no production constructor, no Mockito.

**Pin design (recommended, additive to the existing class; sibling class is the alternative in Open Question 4):**
1. Give `CountingStateProvider` an optional `removeFailure` and an `onPartitionRemoved` override that counts calls and throws it when set.
2. Add a `CountingCloseStrategy implements DeliveryStrategy` recording `close` calls and the partitions it got (and optionally a `closeFailure`).
3. Cases:
   - `proxyRemovalFailureStillClosesTheDeliveryStrategy`: removal throws; `assertThrows(RuntimeException.class, () -> task.close(partitions))`, `assertSame(injected, thrown)`, strategy `closeCalls == 1` with the same partitions. **Red on the unchanged tree** (strategy close count 0).
   - `proxyRemovalFailureStillDropsBufferedRecordsOfShippedStrategies` (`@EnumSource(Shipped.class)` minus `DIRECT`, or `DIRECT` asserting only the injected exception): `put` `BUFFERED_RECORDS` records for partition 0 (the existing `SchemalessTestData.createPrimitiveTypes(TOPIC, PARTITION, BUFFERED_RECORDS)` call, below `BUFFER_COUNT` so nothing inserts), make removal throw, `close([tp0])`, assert `bufferedRecords(shipped, strategy) == 0` and the exception reached the caller. **Red** for the two buffered strategies.
   - `closeRunsBothStepsInOrderWhenNothingThrows` (guards the order proxy-then-strategy; green before and after).
   - `strategyCloseFailureReachesTheCaller` after a successful proxy removal (green before and after).
   - `closeWithoutAStartedTaskDoesNotThrow` (both fields null; green before and after) if the planner wants the null guards pinned.
4. Run the red set on the unchanged `src/main`, record the output, then apply the fix. The 796c75fa precedent (`fix(47-01)`) shipped test + fix + anchor rows in one commit after recording red in the evidence file.

### Anti-Patterns to Avoid
- **Catching in `close()`** to "keep going": changes what reaches Kafka Connect; the requirement is a `finally` and the exception reaching the caller.
- **Reordering the two steps** (strategy first): not asked; the proxy step order is part of the unchanged behaviour.
- **Pinning the both-throw outcome**: it would enshrine the masking the backlog wants to fix.
- **Splitting a pinned help-text phrase across source lines** if an anchor row is to match it: anchors are line-based (`grep -cF`), the pin reads the concatenated runtime string (see Pitfall 5).

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Planning-identifier scan | A new regex | The frozen `49-id-scan.py` run with `python3 -I`, plus a throwaway comparison helper kept outside the repo | The script is "frozen after E-02 of the Phase 48 evidence: later gates run the same bytes" |
| Anchor counting | Counting rows by hand | `verify-merge-invariants.sh` prints `anchor_rows=N` | The gate is the authority |
| Throwing collaborator in the close pin | Mockito | A subclass of `InMemoryState` and a hand-written `DeliveryStrategy` | OpenJ9 + Mockito crash risk; mandated by the ROADMAP |
| Version/date in CHANGELOG | Hand-editing `VERSION` | Leave to Phase 51 (`bump_version.py`) | REL-01 owns it |

**Key insight:** every mechanical check this phase needs already exists; the work is choosing exact strings and keeping the counts consistent in the right commit.

## Settled Research-Flag Items

### Item 1: the duplicate-drop condition (TMO-02) and the TMO-01 wording

**Current help text** `[VERIFIED: ClickHouseSinkConfig.java:841-843, 858]` (verbatim):
```
"Time limit in milliseconds for the phases of one ClickHouse insert listed below; when it is exceeded " +
"the connector fails the batch with a RetriableException, so the Connect framework retries it; " +
"in exactly-once mode the retry reuses insert_deduplication_token and ClickHouse drops duplicates. " +
...
"What it does not bound. On client V2, an insert whose batch has been sent and whose server keeps sending progress headers runs to its natural end. " +
```

**Facts, with their source:**

| Fact | Source | Tag |
|------|--------|-----|
| The token is `<topic>-<partition>-<min>-<max>`, and `getDeduplicationToken()` returns `null` when `partition == -1` | `QueryIdentifier.java` `public String getDeduplicationToken() { if (partition == -1) { return null; } return String.format("%s-%s-%s-%s", topic, partition, minOffset, maxOffset); }` | `[VERIFIED: QueryIdentifier.java (read this session, via cat)]` |
| `partition == -1` only for the two-argument constructor, used only by `Processing.doInsert(List<Record>)` (line 88), reached only when `!isExactlyOnce() && isIgnorePartitionsWhenBatching()` (lines 143-147). Every other insert (lines 62, 170, 183, 188, 202, 214, 235, 240, 249) builds the token from partition and range. `ignorePartitionsWhenBatching` defaults to `"false"` (`ClickHouseSinkConfig.java:384`). So the token **is sent outside exactly-once mode** by default | `Processing.java:62, 88, 143-147` | `[VERIFIED: Processing.java]` read via sed; matches gg7 Phase 44 `44-COMMAND-EVIDENCE.md` row T7 ("only `ignorePartitionsWhenBatching=true` sends none") |
| All four insert paths set it: V2 `insertSettings.setDeduplicationToken` (three methods), V1 `request.set("insert_deduplication_token", ...)` | `ClickHouseWriter.java:1482-1484, 1782-1784, 1930-1932, 2101-2103` | `[VERIFIED: grep + sed]` |
| ClickHouse deduplicates an insert "only when both of the following hold": the destination table keeps a deduplication log, and deduplication is enabled for the query. "Only `*MergeTree` engines support deduplication on insertion"; "For `*ReplicatedMergeTree` engines, the deduplication log is enabled by default"; for non-replicated tables the log is controlled by `non_replicated_deduplication_window`, "which is `0` by default"; with a token ClickHouse "doesn't use the hash sum of the data" | https://clickhouse.com/docs/guides/developer/deduplicating-inserts-on-retries (fetched this session; quoted fragments) | `[CITED: clickhouse.com/docs/guides/developer/deduplicating-inserts-on-retries]` |
| Same page: the log is finite (count window `*_deduplication_window`; `replicated_deduplication_window_seconds` is named, its time rule not explained) | same | `[CITED]` |
| A same-token retry is dropped on a deduplicating engine even when its bytes changed; a table with `non_replicated_deduplication_window = 100` dropped it, a plain `MergeTree` stored every insert; replicated window 10000, seconds 3600, non-replicated default 0 | `DedupTokenRetryLiveTest` (`sameTokenAndDifferentTokenInserts` over `REPLICATED`, `NON_REPLICATED_WINDOW`, `PLAIN`; D-14 `redeliveredRangeOnReplicatedTableIsDroppedWithoutExactlyOnce`, `redeliveredRangeOnPlainTableIsStoredTwice`); `docs/ROLLOUT-v1.7.0_gg2.md` item 1 (measured on 26.9.18.11) | `[VERIFIED: ran this session]` `DedupTokenRetryLiveTest` with `CLICKHOUSE_VERSION=latest CLIENT_VERSION=V2`: `Tests summary: 8 tests, 8 succeeded, 0 failed, 0 skipped`; log lines `DEDUP_TOKEN_RETRY server version=26.10.3.7` and `DEDUP_TOKEN_RETRY settings replicated_deduplication_window=10000 replicated_deduplication_window_seconds=3600 non_replicated_deduplication_window=0` |
| The `replicated_deduplication_window_seconds` limit was read, not waited out | `docs/ROLLOUT-v1.7.0_gg2.md` item 1 ("the measurement read these settings; it did not wait out the time limit") | `[VERIFIED: file read]` |
| Engines other than `MergeTree` and `ReplicatedMergeTree` (for example `SharedMergeTree`) were not covered | `docs/ROLLOUT-v1.7.0_gg2.md` ("An engine such as `SharedMergeTree` on ClickHouse Cloud is not covered") | `[VERIFIED: file read]` |
| V2 `async=false` is the client default and the `async=true` response wait ends at this setting | `ClickHouseWriter.java:1975-1976` javadoc: "With the client's default `async=false` the insert has already run synchronously and the future is complete, so the timeout here only applies when the operator sets `async=true`." | `[VERIFIED: grep -n lines 1975-1976]` |
| The progress headers the stall needs are requested by default | `ClickHouseSinkConfig.java:303` `this.addClickHouseSetting("send_progress_in_http_headers", "1", false);` | `[VERIFIED: grep]` |

**Proposed wording (TMO-02), replaces the clause at lines 843:**
```
"in exactly-once mode the retry reuses insert_deduplication_token, and ClickHouse drops the retried batch only when the target table keeps a deduplication log: " +
"a ReplicatedMergeTree table within replicated_deduplication_window and replicated_deduplication_window_seconds, or a MergeTree table with non_replicated_deduplication_window above 0 " +
"(the default is 0, and a MergeTree table without a window stores the retried batch a second time). " +
```
Notes: "the target table keeps a deduplication log" is the guide's own condition. The second literal names exactly the two table cases the ROADMAP lists as candidates, each measured on `ReplicatedMergeTree`/`MergeTree` (the two window setting names beyond the measured count are documented, not measured, which is why the sentence names no engine other than those two). It does not say "any other table", because other engines were not measured. The query-level condition (deduplication enabled for the query) is documented but deliberately left out to keep the diff to one clause; see Open Question 2.

**Proposed wording (TMO-01), replaces the sentence at line 858:**
```
"What it does not bound. On client V2 with async=false (the default), an insert whose batch has been sent and whose server keeps sending progress headers runs to its natural end. " +
```
The new sentence does not contain the old one (`"On client V2, an insert ..."` has a comma after `V2`), so moving the old wording to the retired list cannot fail against the new text. The `async=true` half is already in the text (H9: "except that on client V2 with async=true the wait for the response still ends at this setting"). The client V1 sentences (lines 849-857) are not touched.

**Pin edits (`InsertTimeoutHelpTextPinUnitTest`), structure as read `[VERIFIED: InsertTimeoutHelpTextPinUnitTest.java:34, 36-105, 107-120]`:** `record Phrase(String id, String text, String evidence)`, `REQUIRED_PHRASES` (17 rows H0..H17 with gaps), `KEPT_PHRASES` (4), `RETIRED_PHRASES` (5), plus `onlyTheDocumentationOfTheKeyChanged`. 17 + 4 + 5 + 1 = 27 cases (baseline run: 27 passed).
- **Rewrite row H5** (id `"H5"`) to the new TMO-01 text above, evidence: `"E-05 progressStreamingV2InsertRunsPastTheBoundOnceTheBodyIsSent; E-10 v2_progress_escape_ms_fixed; ClickHouseWriter.awaitInsertResponse javadoc: async=false is the client default"`.
- **Add `RETIRED_PHRASES`** (additions only): the old H5 text `On client V2, an insert whose batch has been sent and whose server keeps sending progress headers runs to its natural end` and the unconditional duplicate wording `and ClickHouse drops duplicates`.
- **Add rows** H18 `ClickHouse drops the retried batch only when the target table keeps a deduplication log` and H19 `a ReplicatedMergeTree table within replicated_deduplication_window and replicated_deduplication_window_seconds, or a MergeTree table with non_replicated_deduplication_window above 0`, with evidence `DedupTokenRetryLiveTest D-13 sameTokenAndDifferentTokenInserts, D-14 redelivered*; ClickHouse guide deduplicating-inserts-on-retries`. Optional H20 `a MergeTree table without a window stores the retried batch a second time`.
- Resulting count: 17 + 2 (+1) required, 4 kept, 5 + 2 retired, 1 = 31 (32 with H20). The published `docs/ROLLOUT-v1.7.0_gg8.md` row T9 says "27 cases on this tree"; it stays as published.
- No existing assertion is dropped or loosened; `KEPT_PHRASES` still holds `insert_deduplication_token`. Every retired string must be absent from the new text; checked by hand against the proposed strings above (`and ClickHouse drops duplicates` does not occur in "and ClickHouse drops the retried batch only when ...").

**Anchor rows for the help text** (precedent `fork-anchors.txt:254-256` `[VERIFIED: read lines 254-256]`): existing rows `What it does not bound` 1 and `wait for a single ClickHouse insert response` 0 stay true. Add (patterns must sit inside one source line): `ClickHouse drops the retried batch only when the target table keeps a deduplication log` 1 `TMO-02`; `and ClickHouse drops duplicates` 0 `TMO-02`; `On client V2 with async=false (the default), an insert whose batch has been sent` 1 `TMO-01`. That is +3 rows.

### Item 2: the five FORK-DELTA lines, DOC-01 and DOC-02

**Scan result** `[VERIFIED: ran python3 -I .planning/milestones/v1.7.0_gg8-phases/49-release-publication/49-id-scan.py HEAD docs/FORK-DELTA.md]`: `ids: hits=739`, exit 1 (saved to `/tmp/gsd50-idscan-head.txt` for the session; 130 distinct lines). The same script on `3f09b98d` also reads `hits=739` (the milestone-close commit moved paths, not counts). On `CHANGELOG.md` it reads `ids: hits=0` (the bar for the new gg9 section).

**The five lines.** T-49-04 (`49-SECURITY.md:50`) names the commits and gg8 line numbers: `07a83cc7` line 48, `003eb385` :55, `63f6293e` :250, `ff52fe11` :252, `a5cb80cb` :258. `git blame` at HEAD and the content confirm the same paragraphs at HEAD lines **48, 55, 251, 253, 259** (the three after line 69 moved by one when the #870 row was inserted):

| HEAD line | Paragraph | Commit | Hits | Identifier kinds in the scan |
|-----------|-----------|--------|------|------------------------------|
| 48 | RowBinary serialization-failure row (upstream #640 / PR #857) | `07a83cc7` | 7 | `.planning` path, `45-COMMAND-EVIDENCE`, `E-06`, `Phase 45`, `UPS-02`, `WRT-10` |
| 55 | Discovery raw-identifier row (upstream #838 / PR #839) | `003eb385` | 14 | `.planning` path, `28-COMMAND-EVIDENCE`, `45-COMMAND-EVIDENCE`, `E-04`, `E-13`, `NAME-01..06`, `Phase 28`, `UPS-03`, `UPS-04` |
| 251 | Known cost item 13 (closed, residuals open) | `63f6293e` | 10 | `.planning` path, `40-COMMAND-EVIDENCE`, `47-COMMAND-EVIDENCE`, `E-02/03/04/06/07/09/10` |
| 253 | Known cost item 14 (insert timeout) | `ff52fe11` | 38 | `.planning` path, `41-/46-COMMAND-EVIDENCE`, `46-RESEARCH`, `E-03..E-17` |
| 259 | Known cost item 17 (retriable `DataException`) | `a5cb80cb` | 10 | `.planning` path, `39-/42-/47-COMMAND-EVIDENCE`, `E-05/06/13` |

The five lines carry 79 of the 739 hits. All other hit lines (for example 26, 32-40, 82, 89, 237) are older and carry the table's "Pinned by" requirement IDs and ledger references by design; `fork-anchors.txt` itself says `backs-ID is the FORK-DELTA row's "Pinned by" ID`. A literal "zero hits in FORK-DELTA" would need roughly 660 further edits across rows other documents and anchors refer to by ID; that is not what T-49-04 describes (see Open Question 1). Item 13 (line 251) is edited for LIF-01 anyway, and item 14 (line 253) names the help text, so TMO and DOC-02 touch overlapping lines: do the DOC-02 rewrite of those lines in the same edit pass as the LIF-01/TMO wording.

**Recommended scoped acceptance (needs the user's confirmation, Open Question 1):** after the docs commit, (a) none of lines 48, 55, 251, 253, 259 (find them by their opening words, line numbers will shift) matches the scan pattern, (b) the whole-file hit count is at most 739 - 79 = 660 and no line that is not one of the five (and not a deliberately edited row) gained a hit, (c) every line the phase added or rewrote has zero hits. A throwaway helper outside the repo can intersect the scan output with `git diff -U0 <phase-base>..HEAD -- docs/FORK-DELTA.md` added-line ranges. The #870 row (line 69) has zero hits today (`UP-870` has three digits and does not match `\b[A-Z]{2,6}-[0-9]{2}\b`), so keep its Pinned-by ID `UP-870`.

**DOC-01 state at HEAD** `[VERIFIED: sed -n 5p docs/FORK-DELTA.md; git diff 3f09b98d HEAD]`: the ROADMAP's "lines 5 and 318 still describe gg8 as unpublished" is true on `origin/custom_build` only. At HEAD the release-history paragraph is **line 319** and already reads "The release after that is `v1.7.0_gg8`, published on 2026-11-06 from `sync/v1.7.0` by a non-force merge into `custom_build` (`3f09b98d`; the heading of the `1.7.0_gg8` section of `CHANGELOG.md` carries that date) ... The git tag and the GitHub release were created at the merged SHA". Line 5 already says "as `v1.7.0_gg8`, published on 2026-11-06 at the `--no-ff` merge `3f09b98d` on `custom_build` (the heading of the `1.7.0_gg8` section ... carries that date; the tree that `VERSION` names at the merge; the git tag and the GitHub release will be created at the merged SHA by the publish run of the release workflow)". The one stale clause is **`will be created`** on line 5 (change to `were created`). A `grep -noE "not yet published|Unreleased|will be created|to be published|are created at"` also shows line 5 "are created at the merged SHA" (the `v1.7.0_gg7` clause, present tense for a past event; changing it to `were created` is harmless and consistent) and line 315/317 (`Unreleased` there is upstream's historical block; line 317 "are created" is the gg7 paragraph). Remaining DOC-01 work: fix `will be created`; add the gg9 clause to line 5 and a gg9 paragraph after line 319.

**gg9 wording rules (criterion 4):** state-style, no `not yet published`, no `to be`/`will be`, no SHA of its own merge, no `the heading ... carries that date` (the heading reads `Unreleased` until Phase 51), no `Unreleased` mention. Suggested paragraph (adapt): "The release after that is `v1.7.0_gg9`. It carries the monotonic MySQL `_version` of `DebeziumRecordConvertor` (the row of the Connector source table; upstream issue #870), the corrected help text of `clickhouseClientInsertTimeoutMs` (item 14) and the `close(partitions)` fix (item 13). Its changes are in the `1.7.0_gg9` section of `CHANGELOG.md`." Leave out an "Upstream when this tree was frozen" sentence: that is Phase 51's research flag, and the current facts (`ClickHouse/clickhouse-kafka-connect` issue #870 `state: OPEN`, `updatedAt 2026-11-06T18:11:20Z`, tags newest `v1.7.0`, no PR matching the search) were read this session with `gh` but are not a gg9 requirement `[VERIFIED: gh issue view 870 / gh api tags]`.

**FIX-01 document state.**
- FORK-DELTA row for #870 exists at **line 69** (commit `4d080ec5`). Its Pinned-by cell ends with ``UP-870; `DebeziumRecordConvertorTest`, the `fork-anchors.txt` rows for `extractMySqlBinlogVersion`; quick task `261107-2v4` ``. **Remove `quick task 261107-2v4`** (criterion 3: "Neither document names the quick task"). The row already states the rollback consequence ("After deploy, new MySQL `_version` values are at least 2^40, so rolling back to a jar without this row makes later changes lose to the rows written by this one"), the failover limit, the fallback rules and "#870, open at the time of writing" (still `OPEN` today, `[VERIFIED: gh]`). FORK-DELTA item 9 (line 243) already points at the row.
- CHANGELOG has no gg9 section. Format precedent `[VERIFIED: git show 15aa445f -- CHANGELOG.md]`: the gg8 section was started as `# 1.7.0_gg8, Unreleased` with `## Bug Fixes` and `## Known Issues`, and `ee04572b` later set the UTC merge date. The gg8 published section's headings are `## Important Changes`, `## Bug Fixes`, `## Improvements`, `## Known Issues`, `## Build and CI`. No test, script or workflow reads `CHANGELOG.md` (`grep -rln CHANGELOG src/test .github/scripts .github/workflows` returns nothing; only `.github/pull_request_template.md` mentions it).
- The `#870` bullet must say, for a MySQL source with `debeziumCDCEnabled=true`: `_version` is now `(binlog file sequence << 40) | source.pos` when `source.file` is a schema field with a parseable numeric suffix, the sequence is below 2^24 and the position below 2^40; otherwise the previous rules apply unchanged (GTID sequence, then `pos`, then SQL Server, then 0) `[VERIFIED: DebeziumRecordConvertor.java:62-65, 235-345]`; the PostgreSQL `lsn` rule is still first. Quote from the read: `// MySQL binlog _version layout: (file sequence << BINLOG_POS_BITS) | pos, must stay below 2^64 (UInt64)`, `BINLOG_POS_BITS = 40`, `BINLOG_FILE_SEQ_LIMIT = 1L << 24`. Rollback consequence (required by criterion 3): after deploy new values are at least 2^40, so after a rollback of the jar later events lose to rows written with a `_version` at or above 2^40 on a `ReplacingMergeTree(_version, ...)`; ordering across a failover to another MySQL server is not covered. Do not name quick task `261107-2v4` or `UP-870` in the CHANGELOG; name upstream issue #870 and the pin `DebeziumRecordConvertorTest`.
- The pin `DebeziumRecordConvertorTest` has no `@Tag` and passed: **37 passed, 0 failed with Docker unreachable** this session `[VERIFIED: ran]`.
- The CHANGELOG gg9 section also needs: a Bug Fixes (or Improvements) bullet for the help-text correction (the two clauses, no claim beyond the two pins), and a Bug Fixes bullet for `close(partitions)` that claims only what the pins prove (the strategy's `close` runs and the proxy's exception reaches the caller; says it closes the `close(partitions)` residual of the `1.7.0_gg8` Known Issues). The both-throw outcome is not claimed (Open Question 3). The published gg8 section, including its `Known Issues` bullet on `close(partitions)`, is not edited.

### Item 3: the `close(partitions)` seam, FORK-DELTA item 13, anchors

- Code and seam: see Patterns 1 and 2.
- **FORK-DELTA item 13 text to change** (line 251, `[VERIFIED: grep/sed]`): the sentence `Residual, read from the code and not fixed: `ClickHouseSinkTask.close(partitions)` calls `proxySinkTask.onPartitionRemoved` before `deliveryStrategy.close` with no `finally`, so a throw from the first skips the second (outside this change's scope).` is removed and replaced with a statement that `close(partitions)` now runs the strategy's `close` in a `finally` (fixed for `v1.7.0_gg9`) with its pin. The same item says `ClickHouseSinkTaskStopUnitTest, which has seven cases now`; if cases are added to that class the number changes (7 now: baseline run `ClickHouseSinkTaskStopUnitTest: 7 passed`), so restate it or move the pin to a sibling class (Open Question 4). The heading `(closed, residuals open)` stays: three residuals of the helper-client closing remain.
- **FORK-DELTA line 39** (the writer row) says: `three residuals on the writer's own paths stay open, among the five that Known cost 13 lists (the other two belong to the Keeper state provider and to the task's `close(partitions)`)`. After the fix it must read four, and the other one belongs to the Keeper state provider only. This is not in the ROADMAP or the requirements and is easy to miss.
- **CHANGELOG gg8 Known Issues** names the same residual (`close(partitions)` "has the same shape `stop()` had") and the gg8 ROLLOUT note (`docs/ROLLOUT-v1.7.0_gg8.md` lines 85 and 184) lists the helper-client residuals; both are published documents and stay as released. The gg9 section is where the closure is stated.
- **Anchors (current rows, read)** `[VERIFIED: fork-anchors.txt:260-262]`:
```
# Phase 47 (v1.7.0_gg8): ClickHouseSinkTask.stop() runs the proxy task's stop in a finally after the delivery strategy's stop() (LIF-01); rows land in the commit that changes the code
src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTask.java	} finally {	1	LIF-01
src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTask.java	this.proxySinkTask.stop();	1	LIF-01
```
  `grep -cF -e "} finally {" ClickHouseSinkTask.java` is **1 today** and becomes **2** with the new `close()` `finally`. That row **must change 1 -> 2 in the same commit** as the code or the invariant fails at that commit. `this.proxySinkTask.stop();` stays 1 (the new code has no `this.`). Add rows for the new shape, for example `proxySinkTask.onPartitionRemoved(partitions);` 1 and `deliveryStrategy.close(partitions);` 1, backs-ID `LIF-01`, plus a comment line naming this phase (the file's convention: `# Phase NN (v1.7.0_ggN): ...; rows land in the commit that changes the code`). Rows added: +2; the edited row adds none.
- **Count arithmetic.** Data rows at HEAD: `grep -v '^#' .planning/scripts/fork-anchors.txt | grep -c .` = **220** (218 at `3f09b98d` plus the two `UP-870` rows of `4d080ec5`). Phase 50 as proposed: 220 + 3 (help text) + 2 (close) = **225** printed as `anchor_rows=225`. The count is whatever the final commit's file holds; the planner should state the expected number in each commit's plan and re-measure.

## Standard Commands (all verified or run this session)

| Purpose | Command | Result this session |
|---------|---------|---------------------|
| Read-only fetch | `git fetch origin` | `origin/custom_build` = `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e` (unchanged); `git rev-list --left-right --count origin/custom_build...sync/v1.7.0` = `1 23` |
| `testUnit`, Docker unreachable, cache-busted | `DOCKER_HOST=unix:///nonexistent.sock env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain testUnit --rerun [--tests '*Name*']` (same form as `47-COMMAND-EVIDENCE.md` lines 52, 128, 170) | Targeted run of `*DebeziumRecordConvertorTest*`, `*InsertTimeoutHelpTextPinUnitTest*`, `*ClickHouseSinkTaskStopUnitTest*`, `*SourcePlanningIdGuardUnitTest*`: `Tests summary: 89 tests, 89 succeeded, 0 failed, 0 skipped` (37 + 27 + 7 + 18) |
| Live dedup pin | `CLICKHOUSE_VERSION=latest CLIENT_VERSION=V2 env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain test --rerun --tests '*DedupTokenRetryLiveTest*'` | 8 of 8 passed on 26.10.3.7 |
| Full suite for the phase gate | `CLICKHOUSE_VERSION=latest CLIENT_VERSION=V2 env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain test --rerun`, Docker on colima profile `vz` | Not run (instructed). gg8 baseline in `PROJECT.md:77`: 2,928 tests, 0 failures, 18 named skips; `testUnit` 2,325 tests |
| Id scan of a committed doc | `python3 -I .planning/milestones/v1.7.0_gg8-phases/49-release-publication/49-id-scan.py HEAD docs/FORK-DELTA.md` (exit 1 when hits > 0) | FORK-DELTA 739 hits; CHANGELOG 0 hits |
| Anchors invariant | `PRE_TAG=pre-v1.7.0_gg8 UPSTREAM_REF=83808df9a0993cf49b2ceaa4633c782e550c0180 CONFLICTED_PATHS_FILE=.planning/scripts/conflicted-paths-v1.7.0-tail-3.txt bash .planning/scripts/verify-merge-invariants.sh 12e2cf17cca9f5b17917dd9aceaa38b44f3f8b10 <range end SHA>` (the standing tail gate, `.planning/MERGE-CHECKLIST-v1.7.0-tail-3.md` "Gate commands"); it prints `invariants: provenance_paths=... anchor_commits=... anchor_rows=N ... result=PASS` | See "Anchors gate baseline" below |

`PRE_TAG=pre-v1.7.0_gg8` exists locally (`git tag -l "pre-v1.7.0*"` lists it); there is no `pre-v1.7.0_gg9` tag yet (Phase 51). Use an explicit SHA as the range end; the script walks every commit in `12e2cf17..<end>` (281 commits at HEAD), so it takes well over ten minutes, not seconds. Run it in the background once per code commit at most.

### Anchors gate baseline (HEAD of `sync/v1.7.0` at research time)
`[VERIFIED: ran]` the standing tail gate over `12e2cf17..HEAD` (281 commits, wall clock 20 min 59 s) printed:
```
invariants: provenance_paths=11 anchor_commits=306 anchor_rows=220 marker_commits=324 anchor_exempt=0 result=PASS
```
`anchor_rows=220` equals the data-row count of `.planning/scripts/fork-anchors.txt` at HEAD. The gate evaluates every commit, so run it once per code commit at most, in the background, and give it the final SHA; a plan that needs it per task will not fit a wave. Expected after this phase as proposed: `anchor_rows=225` (220 + 3 help-text rows + 2 `close()` rows).

## Common Pitfalls

### Pitfall 1: Reading DOC-02 as "zero scan hits in FORK-DELTA"
**What goes wrong:** the frozen scan reads 739 hits over 130 lines; a zero target is unreachable without rewriting the whole table and breaking the "Pinned by" convention that anchors reuse.
**Why it happens:** the ROADMAP goal sentence ("FORK-DELTA carries no older planning identifier") compresses T-49-04, which is about five lines that gg8 rewrote.
**How to avoid:** get the scoped acceptance of Open Question 1 confirmed first; verify per line, by the opening words of the five paragraphs, not by line number.
**Warning signs:** a plan task that says "scan reads `hits=0` on FORK-DELTA".

### Pitfall 2: Anchor count drift in the `close()` commit
**What goes wrong:** `} finally {` goes 1 -> 2 in `ClickHouseSinkTask.java`; if `fork-anchors.txt` is not edited in the same commit the invariant fails at that commit (it evaluates every commit that contains the file).
**How to avoid:** edit the row (count 2) and add the new rows in the code commit; never in a follow-up.

### Pitfall 3: FORK-DELTA line 39 and the word "five"
**What goes wrong:** item 13's residual is removed but line 39 still says "among the five that Known cost 13 lists (... and to the task's `close(partitions)`)".
**How to avoid:** change both in the docs pass; grep `close(partitions)` in `docs/FORK-DELTA.md` returns lines 39, 251 and nothing else after the edit except the new "fixed" statement.

### Pitfall 4: The quick task name in the #870 row
**What goes wrong:** criterion 3 forbids naming the quick task; the row at line 69 ends with ``quick task `261107-2v4` ``.
**How to avoid:** delete that clause; keep `UP-870` (not matched by the scan and mirrored by the two anchor rows).

### Pitfall 5: A pinned phrase split over two Java string literals
**What goes wrong:** the pin reads the concatenated runtime string, so a split phrase passes the pin, but an anchor row (`grep -cF` on one source line) would count 0. Also a missing space at a literal boundary fails the pin.
**How to avoid:** keep each anchored phrase inside one literal; end each literal with the space the next phrase expects (the existing literals end in `". " +`).

### Pitfall 6: Planning identifiers in `src/main`
**What goes wrong:** `SourcePlanningIdGuardUnitTest` fails `testUnit` if `src/main/java` carries `D-14`, `Phase 46`, `.planning/`, `RESEARCH`, and similar `[VERIFIED: SourcePlanningIdGuardUnitTest.java:39-52, pattern read]`.
**How to avoid:** the help text and the `close()` change carry none; do not add a code comment citing the requirement ID. Tests under `src/test` are not scanned (the existing pin's evidence strings already carry `E-05`).

### Pitfall 7: Global `spotlessApply`
**What goes wrong:** the Spotless config is only `importOrder()` and `removeUnusedImports()` (`build.gradle.kts:565-571`, `googleJavaFormat()` is commented out), yet quick task 261107-2v4 recorded that `spotlessApply` rewrote about 48 unrelated files, which had to be restored with `git checkout -- <path>`; the repo memory records 46 pre-existing violations.
**How to avoid:** do not run `spotlessApply` over the tree. Write imports in the existing order (static imports first, then the rest, each block sorted), run `spotlessCheck` and read only the touched files' lines, or restore any unrelated rewrite before committing.

### Pitfall 8: Both-throw masking claimed or pinned
**What goes wrong:** with the `finally`, a throw from `deliveryStrategy.close` replaces a throw from the proxy removal. Pinning it enshrines the backlog item; claiming "the first exception always reaches the caller" is false.
**How to avoid:** the pin asserts only the proxy-throws case; the CHANGELOG says what the pin proves. If a Known Issues bullet is wanted, base it on a recorded one-off probe like gg8's E-04, not on a pin.

### Pitfall 9: What Kafka Connect does with a throw from `close`
**What goes wrong:** over-claiming the operational benefit. In the Kafka 4.1 `WorkerSinkTask` sources, a `RuntimeException` out of the revoke/lost handler is stored as `rebalanceException` ("The consumer swallows exceptions raised in the rebalance listener, so we need to store exceptions and rethrow when poll() returns") and rethrown from `pollConsumer()` "to stop the task and mark it as failed" `[CITED: raw.githubusercontent.com/apache/kafka/4.1/connect/runtime/src/main/java/org/apache/kafka/connect/runtime/WorkerSinkTask.java]`. So the task fails after the throw either way; the fix keeps the delivery strategy's partition cleanup from being skipped, nothing more. The worker's own runtime version is not the one compiled against (the code comment at `ClickHouseSinkTask.java:171-174` says the worker supplies the Connect API), so state this as "read from the 4.1 sources", not measured.

### Pitfall 10: Tooling quirks recorded in memory
`timeout` does not exist on this macOS (a run with `timeout 900 ./gradlew` exited 127 this session). The test executor JVM defaulted to `semeru-17.0.9` (OpenJ9) in the live run; if a full-suite run exits 255 from the OpenJ9 Mockito crash, delete the core dump and re-run once, or use `-PjavaVersion=21` (`PROJECT.md:109` records a JDK 21 pass). zsh `echo` mangles JSON; redirect to a file. `docker info` works with the colima `vz` profile running (the `default` profile is stopped).

## Code Examples

### Pin skeleton for the new `close()` cases (reflection seam, no Mockito)
```java
// Source: pattern of ClickHouseSinkTaskStopUnitTest.java (read this session); names are proposals
private static final class CountingStateProvider extends InMemoryState {
    private int closeCalls = 0;
    private int removeCalls = 0;
    private RuntimeException removeFailure;

    @Override
    public void close() { closeCalls++; }

    @Override
    public void onPartitionRemoved(Collection<TopicPartition> removedPartitions) {
        removeCalls++;
        if (removeFailure != null) {
            throw removeFailure;
        }
        super.onPartitionRemoved(removedPartitions);
    }
}

@Test
void proxyRemovalFailureStillClosesTheDeliveryStrategy() {
    try (Harness harness = new Harness(REMOVAL_FAILS_CONNECTOR)) {
        IllegalStateException failure = new IllegalStateException(REMOVAL_FAILURE);
        harness.provider.removeFailure = failure;
        CountingCloseStrategy strategy = new CountingCloseStrategy();
        harness.useStrategy(strategy);
        List<TopicPartition> partitions = List.of(new TopicPartition(TOPIC, PARTITION));

        RuntimeException thrown = assertThrows(RuntimeException.class, () -> harness.task.close(partitions));

        assertSame(failure, thrown, FAILURE_REACHES_CALLER);
        assertEquals(ONE_CALL, strategy.closeCalls, STRATEGY_CLOSED_ONCE);
        assertEquals(partitions, strategy.closedPartitions, SAME_PARTITIONS);
    }
}
```
`Harness.close()` already unregisters the task MBean (`statistics.unregisterMBean()`), so a case that does not call `task.stop()` leaks nothing.

### Red-first record (shape of the gg8 evidence)
```sh
DOCKER_HOST=unix:///nonexistent.sock env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain testUnit --rerun --tests '*ClickHouseSinkTaskStopUnitTest*' > /tmp/gsd50/red-lif01.log 2>&1
# expect: the proxy-throws case and the two buffered-strategy cases FAILED on the unchanged src/main; the other cases PASSED
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| Help text: "ClickHouse drops duplicates" in exactly-once mode | Drop only on a table that keeps a deduplication log | This phase | Matches the ClickHouse guide and the `D-13/D-14` live pins |
| `stop()` skipped the writer stop on a throwing strategy | `try`/`finally` (gg8, `796c75fa`) | gg8 | `close()` gets the same shape here |
| ClickHouse `insert_deduplicate` default-based dedup | `deduplicate_insert` setting, default `enable` since 26.2 (guide: "Since version 26.2, `deduplicate_insert` defaults to `enable`"; legacy `insert_deduplicate` read only under `backward_compatible_choice`) | 26.2 | Why the help text should not state a version-dependent query-level default `[CITED: clickhouse.com/docs/guides/developer/deduplicating-inserts-on-retries]` |

**Deprecated/outdated:** the gg8 ROLLOUT row T9 notes both wordings this phase corrects (the progress sentence without `async=false`, and the duplicate clause without the table condition); the published note stays as released.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The user wants DOC-02 satisfied by rewording the five T-49-04 lines (and a scoped scan), not by a zero scan of the whole FORK-DELTA | Item 2, Open Question 1 | Under-delivers if the user meant the whole file (about 660 more edits); over-delivers nothing |
| A2 | Leaving the query-level deduplication condition and the "token also sent outside exactly-once mode" fact out of the help text is acceptable | Item 1, Open Question 2 | The text stays true but incomplete; adding them needs two more pin rows |
| A3 | Pinning the `close()` cases inside `ClickHouseSinkTaskStopUnitTest` (not a new class) is acceptable | Pattern 2, Open Question 4 | Only the "seven cases" statement in item 13 must change either way |
| A4 | Kafka Connect's runtime behaviour on a throw from `close` is as read in the 4.1 branch sources | Pitfall 9 | Only matters if the CHANGELOG states it; recommended wording avoids stating it |
| A5 | gg9 FORK-DELTA wording without any pre-publication-true statement stays true after Phase 51 | Item 2 | Phase 51's criterion would catch a violation |

## Open Questions

1. **What does the DOC-02 acceptance scan mean?**
   - What we know: the frozen scan reads 739 hits on FORK-DELTA (130 lines), 79 of them in the five T-49-04 lines (48, 55, 251, 253, 259); the other hits are the table's Pinned-by IDs and older references.
   - What's unclear: whether "FORK-DELTA carries no older planning identifier" (ROADMAP goal) means those five lines only, or the file.
   - Recommendation: scoped reading (A1) with the three checks in Item 2. Ask the user once, at plan time, since it changes the size of the docs plan by two orders of magnitude.

2. **Should the help text also state the query-level condition and the token outside exactly-once mode?**
   - What we know: the guide gives two conditions (table log; deduplication enabled for the query); the token is sent outside exactly-once mode by default (read from code, measured by `D-14`); the text's last sentence already says `with exactlyOnce=false the retry can duplicate rows`.
   - Recommendation: no. One clause, one condition, matching the ROADMAP's candidate facts; both extra facts can go in CHANGELOG/FORK-DELTA if wanted.

3. **Both-throw outcome of `close()`.**
   - What we know: out of scope by the ROADMAP; Java `finally` semantics replace the first exception.
   - Recommendation: do not pin; do not claim. If a Known Issues bullet is wanted, record a one-off probe (gg8 E-04 precedent) and word it "measured, not pinned".

4. **Where does the `close()` pin live?**
   - Recommendation: add the cases to `ClickHouseSinkTaskStopUnitTest` (reuses `Harness`, `Shipped`, `bufferedRecords`; additive; update its class Javadoc and the "seven cases" figure in item 13), or a sibling class with its own small helpers if the planner prefers to keep that figure true. Either is additive and Docker-free.

5. **Rewording item 14 (line 253)** is both a DOC-02 line (38 hits) and the item that documents the help text. Recommend one edit that drops the IDs and, in the same sentence that already names `InsertTimeoutHelpTextPinUnitTest`, mentions the two corrected clauses; confirm no measured number is lost when the evidence IDs go (the numbers stay, the `E-nn` pointers go).

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| JDK (Gradle launcher) | all runs | yes | OpenJDK 21.0.12.1 (Homebrew) | n/a |
| JDK 17 toolchain for the test JVM | `testUnit`, `test` | yes | `semeru-17.0.9` (OpenJ9) in the live run | `-PjavaVersion=21` if the OpenJ9 Mockito crash recurs |
| Gradle wrapper | all runs | yes | 9.8.2 | n/a |
| Docker (colima profile `vz`) | live pins, full suite | yes | client 29.8.2; `vz` Running, `default` Stopped | n/a (Docker-free runs use `DOCKER_HOST=unix:///nonexistent.sock`) |
| ClickHouse server image | `DedupTokenRetryLiveTest`, full suite | yes (pulled by Testcontainers) | `latest` = 26.10.3.7 this session | n/a |
| python3 | id scan | yes | 3.14.8 | n/a |
| git, gh | fetch, upstream reads | yes | gh 2.102.0 | n/a |
| `timeout` binary | n/a | no | n/a | do not use it |

**Missing dependencies with no fallback:** none.

## Validation Architecture

Skipped as a formal section: `workflow.nyquist_validation` is `false` in `.planning/config.json`. The planner's verification commands are in "Standard Commands" above; per-requirement checks:

| Req | Check | Command |
|-----|-------|---------|
| TMO-01, TMO-02 | pin red before, green after; old wordings absent | `... testUnit --rerun --tests '*InsertTimeoutHelpTextPinUnitTest*'` |
| LIF-01 | red recorded on unchanged tree, green after; strategy close runs, exception reaches caller | `... testUnit --rerun --tests '*ClickHouseSinkTaskStopUnitTest*'` |
| FIX-01 | #870 pins green with Docker unreachable | `... testUnit --rerun --tests '*DebeziumRecordConvertorTest*'` (37 baseline) |
| DOC-01 | no `will be created`, `not yet published`, `to be published` about gg8; no own-merge SHA in gg9 wording | `grep -nE "will be created|not yet published|to be published" docs/FORK-DELTA.md` returns nothing |
| DOC-02 | scoped scan per Open Question 1 | `49-id-scan.py` on the committed tip plus the added-line comparison |
| Gate | `testUnit --rerun` Docker unreachable green; full `test --rerun` latest x V2 with 18 named skips; anchors invariant `result=PASS` with the expected `anchor_rows` | commands above |

## Security Domain

`security_enforcement` is not `false` (absent/true), ASVS level 1.

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | n/a (no auth surface touched) |
| V3 Session Management | no | n/a |
| V4 Access Control | no | n/a |
| V5 Input Validation | no | n/a (documentation string; no input path changes) |
| V6 Cryptography | no | n/a |
| V7 Error Handling and Logging | yes (narrowly) | `close()` adds no logging and no new exception handling; the exception passes through; AGENTS.md: never log secrets or record data |
| V14 Configuration | yes (narrowly) | Help text is documentation only; no default, validator or key changes (`onlyTheDocumentationOfTheKeyChanged` pins type, default, validator, importance, display name and width) |

### Known Threat Patterns

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| Documents naming a host, credential or planning identifier (T-49-04 shape) | Information disclosure | Angle-bracket values only; id scan on the added lines; the hygiene scan of gg8 (`49-hygiene-check.py --strict`) is the precedent if the planner wants it |
| A weakened pin or anchor lets a sync silently drop a fork behaviour | Tampering | Only additions to retired lists and rows; no assertion removed; anchor count changed in the same commit as its rows |
| Cleanup skipped on a throwing step (resource/state not released) | Denial of service (task state) | The `finally` in `close()` |

## Sources

### Primary (HIGH confidence)
- Repository files read this session: `ClickHouseSinkConfig.java` (825-885), `ClickHouseSinkTask.java` (158-195), `InsertTimeoutHelpTextPinUnitTest.java` (all), `ClickHouseSinkTaskStopUnitTest.java` (all), `DebeziumRecordConvertor.java` (225-350), `fork-anchors.txt` (252-265), `ProxySinkTask.java`, `Processing.java` (50-135), `QueryIdentifier.java`, `DedupTokenRetryLiveTest.java`, `build.gradle.kts` (215-300, 565-577), `SourcePlanningIdGuardUnitTest.java`, `verify-merge-invariants.sh`, `docs/FORK-DELTA.md` (lines 5, 39, 48-69, 243-259, 315-327), `CHANGELOG.md` (top 100 lines), `docs/ROLLOUT-v1.7.0_gg2.md` item 1, gg7 Phase 44 `44-COMMAND-EVIDENCE.md` row T7 text, gg8 `49-SECURITY.md` T-49-04, `49-id-scan.py`, `.planning/quick/261107-2v4-*/261107-2v4-SUMMARY.md`.
- Commands run: `git fetch origin`; `49-id-scan.py` on HEAD and `3f09b98d`; `testUnit --rerun` (89 tests, 89 passed, Docker unreachable); `DedupTokenRetryLiveTest` (8/8 on ClickHouse 26.10.3.7); `gh issue view 870`; `gh api .../tags`.

### Secondary (MEDIUM confidence)
- https://clickhouse.com/docs/guides/developer/deduplicating-inserts-on-retries - deduplication conditions, window settings, token semantics (fetched; the model-summarised fragments quoted above).
- https://raw.githubusercontent.com/apache/kafka/4.1/connect/runtime/src/main/java/org/apache/kafka/connect/runtime/WorkerSinkTask.java - `onPartitionsRemoved` storing `rebalanceException`, rethrow in `pollConsumer` (fetched; summarised).

### Tertiary (LOW confidence)
- None.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH - no new dependency; existing tooling run this session.
- Architecture (seams, anchors, counts): HIGH - code and rows read, baseline tests run.
- Help-text facts: HIGH for the measured engine behaviour (re-run live); MEDIUM for the documented window settings not measured here (named as documented).
- Pitfalls: HIGH for 1-8, MEDIUM for 9 (Kafka runtime behaviour read from sources, not measured).
- DOC-02 acceptance: MEDIUM until the user answers Open Question 1.

**Research date:** 2026-11-07
**Valid until:** 2026-11-14 (the `origin/custom_build` tip and upstream issue state can move; re-fetch before planning)

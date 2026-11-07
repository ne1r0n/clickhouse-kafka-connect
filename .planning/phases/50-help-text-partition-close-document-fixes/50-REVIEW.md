---
phase: 50-help-text-partition-close-document-fixes
reviewed: 2026-11-07T00:00:00Z
depth: standard
files_reviewed: 6
files_reviewed_list:
  - src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkConfig.java
  - src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTask.java
  - src/test/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTaskStopUnitTest.java
  - src/test/java/com/clickhouse/kafka/connect/sink/InsertTimeoutHelpTextPinUnitTest.java
  - CHANGELOG.md
  - docs/FORK-DELTA.md
findings:
  critical: 0
  warning: 3
  info: 1
  total: 4
  necessity: 0
status: issues_found
---

# Phase 50: Code Review Report

**Reviewed:** 2026-11-07
**Depth:** standard
**Files Reviewed:** 6
**Status:** issues_found

## Summary

The phase makes three changes: the `clickhouseClientInsertTimeoutMs` help text, a try/finally in `ClickHouseSinkTask.close(partitions)`, and the matching CHANGELOG and FORK-DELTA entries. I read the diff `8d7d5d6a~1..HEAD` for the six files and checked each claim against the code. I did not run the tests.

- **Help text:** The token claim matches the code. `QueryIdentifier.getDeduplicationToken()` returns null only for the two-argument constructor. `Processing.doLogic` reaches that constructor (via `doInsert(records)`) only when `!exactlyOnce && ignorePartitionsWhenBatching`. The `async=false` scoping matches the `awaitInsertResponse` javadoc. The test pins reference `DedupTokenRetryLiveTest` methods that exist.
- **`close()`:** The try/finally is correct for the single-throw cases, and the tests pin them with `assertSame`.
- **Documents:** Three problems are below. One is an engine-coverage gap in the help text. One is planning identifiers left in the edited FORK-DELTA paragraphs. One is an undocumented "both steps throw" outcome. There is also one informational note on `VERSION`.

## Warnings

### WR-01: Help text treats the deduplication log as a ReplicatedMergeTree-versus-MergeTree split and misses ClickHouse Cloud

**File:** `src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkConfig.java:843-845`
**Issue:** The new text says ClickHouse drops a retried batch "only when" the table is a `ReplicatedMergeTree` within `replicated_deduplication_window` or a `MergeTree` with `non_replicated_deduplication_window` above 0. It then says "a `MergeTree` table without a window stores the retried batch a second time". This is stated as an exhaustive rule. The project supports ClickHouse Cloud, and `AGENTS.md` describes cloud integration tests.

I did not verify this against Cloud. On Cloud a plain `MergeTree` DDL is typically created as `SharedMergeTree`, which I believe deduplicates through the replicated window settings. If so, the claim that a `MergeTree` table without a window stores the batch twice is wrong for Cloud users. The text also names only the `ReplicatedMergeTree` engine. It does not cover the rest of the family (`ReplicatedReplacingMergeTree`, which the CDC use case runs on) or the non-replicated `ReplacingMergeTree`. `DedupTokenRetryLiveTest`, which the pins H19 and H20 cite as evidence, covers only the REPLICATED, NON_REPLICATED_WINDOW and PLAIN engines on the local Docker cluster.

**Fix:** Phrase it by behavior, not by two named engines. For example: "...only when the target table keeps a deduplication log: a replicated table (ReplicatedMergeTree family, SharedMergeTree on ClickHouse Cloud) within `replicated_deduplication_window` and `replicated_deduplication_window_seconds`, or a non-replicated MergeTree-family table with `non_replicated_deduplication_window` above 0 (the default is 0 and such a table stores the retried batch a second time)." If Cloud behavior is not checked, say the Cloud case is unverified. Adjust pins H18 to H20 to match.

### WR-02: Planning identifiers remain in FORK-DELTA paragraphs this phase edited

**File:** `docs/FORK-DELTA.md:5`, and the writer row and the issue #870 row of the Connector source table
**Issue:** The phase instruction is that FORK-DELTA carries no planning identifiers in the paragraphs it touches. Commit `3f9cafb1` removed `NAME-01..06`, `UPS-02..04` and `WRT-10`. The rewritten text still carries the following.

- `CLS-01, CLS-02, CLS-04` in the evidence column of the writer row. The row is one of the edited ones, and `CLS-xx` are requirement IDs from `.planning/REQUIREMENTS.md`.
- `UP-870` in the evidence column of the new MySQL `_version` row. It is also a requirement ID.
- The edited intro paragraph, line 5, still reads "Phases 13 to 15", "Phases 17 to 19", "Phases 21 to 23", "Phases 25 to 28", "Phases 30 and 31" and "Phases 33 to 37". These are planning phase numbers. The phase appended the `v1.7.0_gg9` clause to this very paragraph.

The same file also carries other planning ids outside the edited paragraphs: `BLD-xx`, `DEPS-xx`, `TMO-01..03`, `Phase 45 review WR-02` and `E-07`. Whether they are in scope depends on how the phase defines "no planning identifiers". As written, the remaining ids in the edited paragraphs are a gap.

**Fix:** In the edited paragraphs, replace the ids with the test or code names they stand for: `CLS-01, CLS-02, CLS-04;` becomes just the test names, and `UP-870;` becomes "upstream issue #870" (already named in the same row). Rewrite the line 5 phase ranges as release names (for example "the hardening that shipped as `v1.7.0_gg1`"). If the scan only covers the five paragraphs, say so in the phase gate record. Otherwise widen it to the whole file.

### WR-03: When both the partition removal and the strategy's `close` throw, the removal's exception is silently lost, and the documents are silent or wrong about it

**File:** `src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTask.java:163-172`, `docs/FORK-DELTA.md` (item 13), `CHANGELOG.md` (the `close(partitions)` bullet)
**Issue:** A `finally` block that throws replaces the in-flight exception. If `proxySinkTask.onPartitionRemoved` throws and `deliveryStrategy.close` also throws, the caller sees only the strategy's exception. The removal's failure is gone, with no `addSuppressed` and no log line. The `stop()` paragraph in FORK-DELTA documents this exact limit for `stop()`: "the proxy's exception is thrown and the strategy's is dropped, not attached as suppressed". The new `close(partitions)` text says only "the removal's exception is the one `close(partitions)` throws" and "The case where both ... throw is not pinned". The first sentence is true only when the strategy's `close` does not throw. The second does not say which exception wins. The test javadoc also leaves the case unpinned. The state provider's `onPartitionRemoved` is the Keeper-backed, consistency-critical path, so losing its failure hides the more important error.

**Fix:** Either keep the code and state the outcome, as the `stop()` paragraph does ("when both throw, the strategy's exception is thrown and the removal's is dropped, with no log line"). Or preserve both:
```java
@Override
public void close(Collection<TopicPartition> partitions) {
    LOGGER.debug("close: {}", partitions);
    RuntimeException removalFailure = null;
    try {
        if (proxySinkTask != null) {
            proxySinkTask.onPartitionRemoved(partitions);
        }
    } catch (RuntimeException e) {
        removalFailure = e;
    }
    try {
        if (deliveryStrategy != null) {
            deliveryStrategy.close(partitions);
        }
    } catch (RuntimeException e) {
        if (removalFailure != null) {
            removalFailure.addSuppressed(e);
        } else {
            throw e;
        }
    }
    if (removalFailure != null) {
        throw removalFailure;
    }
}
```
If you take the second option, pin the both-throw case in `ClickHouseSinkTaskStopUnitTest`.

## Info

### IN-01: `VERSION` is still `v1.7.0_gg8` while CHANGELOG and FORK-DELTA describe `v1.7.0_gg9`

**File:** `VERSION:1`, `CHANGELOG.md:1`, `docs/FORK-DELTA.md:5`
**Issue:** The CHANGELOG head is `# 1.7.0_gg9, Unreleased`. FORK-DELTA line 5 says the tree is `v1.7.0_gg9` ("the tree that `VERSION` names at the merge"). `VERSION` still names `v1.7.0_gg8`, which is already tagged. `AGENTS.md` requires the `VERSION` bump together with the CHANGELOG update. This is consistent only if a later release step bumps it, and the documents do not say so. Until then, a build from this tree reports `gg8`.
**Fix:** Bump `VERSION` in the release plan, or add a sentence to the CHANGELOG head stating that `VERSION` is bumped at the release merge.

---

_Reviewed: 2026-11-07_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_

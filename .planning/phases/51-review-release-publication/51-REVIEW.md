---
phase: 51-review-release-publication
reviewed: 2026-11-07T21:45:00Z
depth: standard
diff_base: 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e
files_reviewed: 11
files_reviewed_list:
  - src/main/java/com/clickhouse/kafka/connect/sink/data/convert/DebeziumRecordConvertor.java
  - src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkConfig.java
  - src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTask.java
  - src/test/java/com/clickhouse/kafka/connect/sink/data/convert/DebeziumRecordConvertorTest.java
  - src/test/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTaskStopUnitTest.java
  - src/test/java/com/clickhouse/kafka/connect/sink/InsertTimeoutHelpTextPinUnitTest.java
  - CHANGELOG.md
  - docs/FORK-DELTA.md
  - VERSION
  - .planning/scripts/fork-anchors.txt
  - docs/ROLLOUT-v1.7.0_gg8.md
findings:
  critical: 0
  warning: 4
  info: 2
  total: 6
status: issues_found
rounds: 2
---

# Phase 51: Code Review Report

**Reviewed:** 2026-11-07T21:45:00Z
**Depth:** standard
**Files Reviewed:** 11
**Status:** issues_found

## Round 1

reviewer_agent_id: a5c3f5202b7a95c49

No Critical finding. The production change is small and correct: the MySQL binlog `_version` packing, its range guards and the fallback order match the code and the tests, `close(partitions)` runs the strategy `close` in a `finally`, the released CHANGELOG sections are byte-identical to the gg8 tag, the fork-anchors file holds all 225 rows (recounted, 0 mismatches), and the FORK-DELTA numbers recount exactly. The four Warnings are documentation or help-text accuracy defects: a stale configuration help text, two overstated or contradicted statements in FORK-DELTA, and one imprecise statement in the published gg8 note that is routed to the user.

### WR-01: `debeziumCDCEnabled` help text still lists the old `_version` sources

**File:** `src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkConfig.java:795`
**Issue:** The documentation string of `debeziumCDCEnabled` says the converter "injects _version (from source.lsn / gtid / change_lsn)". After this release a MySQL `_version` normally comes from `source.file` and `source.pos` (`extractMySqlBinlogVersion`), which the text does not mention, and `source.pos` and `commit_lsn` were already missing. This is the operator-visible description of the option that the #870 change alters. The CHANGELOG, FORK-DELTA row and the Javadoc of `DebeziumRecordConvertor` were updated; this one string was not, so the one place an operator reads the rule says something that is no longer how a MySQL source is versioned. The Phase 50 pin does not cover this key.
**Fix:** Reword the string to the same order the Javadoc uses, for example: "injects _version (PostgreSQL source.lsn; MySQL (binlog file sequence << 40) | source.pos, else gtid sequence, else source.pos; SQL Server commit_lsn/change_lsn) and is_deleted columns." Because the string is a `ClickHouseSinkConfig` text change, pair it with a pin case in `InsertTimeoutHelpTextPinUnitTest`-style form and keep the CHANGELOG bullet in step. If the change is deferred, record the stale text as a known limit in FORK-DELTA row 69.

### WR-02: FORK-DELTA item 13 says all removal-throws cases were red on the unchanged tree

**File:** `docs/FORK-DELTA.md:257`
**Issue:** The item states for `ClickHouseSinkTaskStopUnitTest`: "its cases where the removal throws were red on the unchanged tree and green after the fix". Phase 50 E-05 recorded 3 failures of 14: `proxyRemovalFailureStillClosesTheDeliveryStrategy` and the AT_LEAST_ONCE_BUFFERED and EXACTLY_ONCE_BUFFERED rows of `proxyRemovalFailureStillDropsTheBufferedRecordsOfEachShippedStrategy`. The evidence says in so many words "the DIRECT row passed because that strategy buffers nothing". The DIRECT row also throws in the removal, so the sentence is false for it. The other new cases (`closeRunsThePartitionRemovalBeforeTheStrategyClose`, `strategyCloseFailureReachesTheCallerAfterThePartitionRemoval`, `closeWithoutAStartedTaskDoesNotThrow`) do not make the removal throw and were green before as well, which is fine but means the claim is not "all cases where the removal throws". This is the same kind of over-reach that the CHANGELOG bullet carefully avoids ("Pinned by ... The case where both steps throw is not pinned").
**Fix:** Replace the clause with the measured one: "three of its cases, the strategy-close case and the AT_LEAST_ONCE_BUFFERED and EXACTLY_ONCE_BUFFERED rows of the shipped-strategy case, were red on the unchanged tree and green after the fix; the DIRECT row passes either way because that strategy buffers nothing".

### WR-03: FORK-DELTA item 14 contradicts the corrected help text on `exactlyOnce=false`

**File:** `docs/FORK-DELTA.md:259`
**Issue:** The paragraph on the rollout consequence of a timed-out insert still reads "With `exactlyOnce=false` the redelivery inserts the batch again, a duplicate; with `exactlyOnce=true` the retry reuses the deduplication token (read from the code)". Later in the same item, and in the new help text, the CHANGELOG bullet and `QueryIdentifier.getDeduplicationToken`, the token is reused in every mode except `exactlyOnce=false` with `ignorePartitionsWhenBatching=true` (`Processing.doLogic` line 143 is the only caller of the token-less two-argument `QueryIdentifier`), and whether the retried batch is dropped depends on the table. `DedupTokenRetryLiveTest.redeliveredRangeOnReplicatedTableIsDroppedWithoutExactlyOnce` shows a redelivered range on a `ReplicatedMergeTree` table dropped with `exactlyOnce=false`, so "a duplicate" is not the outcome in general. One document therefore tells a reader both things. This is the cross-document agreement of mandated confirmation (l) for the help-text change set, and it is the sentence TMO-02 was meant to retire from the published text.
**Fix:** Reword to the conditional form already used elsewhere in the item: "With `exactlyOnce=false` the redelivery inserts the batch again under the same `insert_deduplication_token` unless `ignorePartitionsWhenBatching=true` (then no token is sent), and the server drops it only when the table keeps a deduplication log; with `exactlyOnce=true` the retry reuses the token (read from the code)". Keep the "read from the code" label.

### WR-04: gg8 note row T8 carries the same unconditional "a duplicate" statement (route to the user, do not edit)

**File:** `docs/ROLLOUT-v1.7.0_gg8.md:67`
**Issue:** Row T8 says "With `exactlyOnce=false` the redelivery inserts the batch again, a duplicate". For the gg8 jar this is imprecise for the same reason as WR-03: the token logic is identical in gg8, so with `exactlyOnce=false` and the default `ignorePartitionsWhenBatching` a redelivered range on a table with a deduplication log is dropped. The row labels the claim "derived", and section item 3 of the same note is correctly hedged ("a duplicate is possible ... in a table that do[es not]..."), so the note contradicts itself on the same point. Commit 315f5de1 corrected the T9 row and the WR-21 flag but did not touch T8. A published note is edited only on the user's direct word, so this is a report, not a fix request.
**Fix:** Ask the user whether to amend T8 in the published gg8 note to the conditional wording of WR-03. If the user declines, no gg9 document should repeat the gg8 wording; the gg9 CHANGELOG bullet and help text already state the conditional form.

### IN-01: `awaitInsertResponse` Javadoc still says ClickHouse drops duplicates unconditionally

**File:** `src/main/java/com/clickhouse/kafka/connect/sink/db/ClickHouseWriter.java:1972-1973`
**Issue:** The Javadoc of `awaitInsertResponse` says "In exactly-once mode the retry reconstructs the same block (deterministic offsets + insert_deduplication_token), so ClickHouse drops duplicates." This is the unconditional clause the phase removed from the help text, and it contradicts the new text and `DedupTokenRetryLiveTest` (a table without a deduplication log stores the retried batch again). The file is outside the changed set, so this is Info, but it is the last place in `src/main` that states the old claim.
**Fix:** Change to "...so ClickHouse drops the retried batch when the target table keeps a deduplication log", and add a `fork-anchors` count-0 row for the old wording only if the user wants the same guard the help text has.

### IN-02: Two guards of `extractMySqlBinlogVersion` are not reached by any test

**File:** `src/test/java/com/clickhouse/kafka/connect/sink/data/convert/DebeziumRecordConvertorTest.java:617-630`
**Issue:** The tests pin the upper bounds (file sequence 2^24, position 2^40, the largest packable value 2^64 - 1) and the unparseable suffixes. The `position < 0` branch (a negative `source.pos` falls back to the old rules), a file sequence of 0 (`binlog.000000`, packed value equal to the position) and a non-`Long` `Number` for `source.pos` are not exercised. The CHANGELOG says the tests pin "its range guards", which is true for the two upper limits it names (the claim does not mention a lower bound), so this is not an overclaim, only a gap in the pin.
**Fix:** Add one case per branch to `version_mysqlBinlog_outOfRange_fallsBack`: `mysqlVersion("c", "binlog.000004", -1L, null)` expecting the old fallback (pos `-1` gives `BigInteger.valueOf(-1)` from the pos rule, so assert the actual outcome first), `mysqlVersion("c", "binlog.000000", 1031L, null)` expecting 1031, and an `INT32` `pos` field expecting the packed value.

---

round: 1 findings: 6

## Mandated confirmations (REV-01)

(a) Pass. Every bullet of the CHANGELOG 1.7.0_gg9 section was read against its pin. The `_version` bullet is pinned by `DebeziumRecordConvertorTest` for the packing rule, the 2^24 and 2^40 guards, the fallback to the GTID sequence and to `source.pos`, and the PostgreSQL `lsn` precedence, and it says that the failover and Rollback statements are not pinned. The `close(partitions)` bullet is pinned by `ClickHouseSinkTaskStopUnitTest` and says the both-throw case is not pinned and that the Known Issues reference is a note, not a pinned claim. The #870 closing sentence now reads "the failover and Rollback statements follow from the rule and are not pinned", which is accurate. The help-text bullet is pinned by `InsertTimeoutHelpTextPinUnitTest` (H5, H18, H19, H20 and the two retired phrases) and honestly excepts the parenthetical default of 0. Every `Pinned by` class exists under `src/test` (the changelog checker reports the three classes and `OK`). IN-02 is a coverage gap only.

(b) Pass. `extractMySqlBinlogVersion` returns `(seq << BINLOG_POS_BITS) | pos` with `BINLOG_POS_BITS = 40`, requires `seq < 2^24` (`BINLOG_FILE_SEQ_LIMIT = 1L << 24`) and `0 <= pos < 2^40`. The sum of the two widths is 64, so the largest packable value is `(2^24 - 1) << 40 | (2^40 - 1) = 2^64 - 1`, which fits UInt64, and `version_mysqlBinlog_maxPackedValue_fitsUInt64` asserts exactly that. `binlog.16777216` and `pos = 2^40` both fall back, the suffix must start with an ASCII digit so `+5` and `-5` never reach `Long.parseLong`, and an overflowing suffix raises `NumberFormatException` and falls back. The Rollback arithmetic is right: a file sequence of at least 1 gives at least `1 << 40`, and a sequence of 0 gives just the position.

(c) Pass. `extractVersion` runs in this order: PostgreSQL `lsn`, then `extractMySqlBinlogVersion`, then the GTID sequence, then `source.pos`, then the SQL Server commit/change LSN pair, then 0. The CHANGELOG, FORK-DELTA row 69 and the two Javadocs state the same order, and the fallback tests (null file, absent file field, unparseable file, out of range) walk the GTID-then-`pos` steps.

(d) Pass for the code and the CHANGELOG, with WR-02 on FORK-DELTA wording. `ClickHouseSinkTask.close(partitions)` calls `proxySinkTask.onPartitionRemoved` inside a `try` and `deliveryStrategy.close(partitions)` in the `finally`, so the removal's exception still reaches the caller when the strategy `close` does not throw. `AtLeastOnceBufferStrategy.close` and `ExactlyOnceBufferStrategy.close` drop the buffered records of the closed partitions, and `DirectDeliveryStrategy.close` is a no-op. The case where both throw (the strategy's exception then replaces the removal's) is claimed in neither the CHANGELOG nor FORK-DELTA as pinned, which matches deferred Phase 50 WR-03. The `} finally {` count of 2 in `ClickHouseSinkTask.java` equals the real count (stop and close).

(e) Pass for the help text, with WR-03 and WR-04 against other prose. `QueryIdentifier.getDeduplicationToken` returns `topic-partition-minOffset-maxOffset` and null only when the partition is -1, which only the two-argument constructor sets; `Processing.doLogic` (line 143) uses that constructor only when `exactlyOnce=false` and `ignorePartitionsWhenBatching=true`. `ClickHouseWriter` sets `insert_deduplication_token` from the token on the three client V2 routes and through `getMutationRequest` on client V1. The deduplication-log condition in the text (`ReplicatedMergeTree` within `replicated_deduplication_window` and `replicated_deduplication_window_seconds`, or `MergeTree` with `non_replicated_deduplication_window` above 0, default 0) is what `DedupTokenRetryLiveTest` measured (REPLICATED, NON_REPLICATED_WINDOW and PLAIN). One residual that is not in the text: a user value for `insert_deduplication_token` in `clickhouseSettings` overrides the connector's token (the code comment in `ClickHouseWriter` says so); the help text does not claim otherwise. The Cloud SharedMergeTree wording is the deferred WR-01 of Phase 50 and is not re-filed.

(f) Pass. `git diff --shortstat` over `src build.gradle.kts gradle .github` reads 366 files, 48361 insertions, 1288 deletions at HEAD and 364, 47983, 1260 at `v1.7.0_gg8`; over `src/main` it reads 44, 3656, 349 and 43, 3578, 333. Gg8 to HEAD reads 6 files, 384 and 34 (3 files, 80 and 18 in `src/main`; 3 files, 304 and 16 in `src/test`), and the per-file figures in the FORK-DELTA paragraph (68 and 11, 4 and 2, 8 and 5) match `--numstat`. `51-fd-recount.py v1.7.0_gg8 HEAD` gives gg8 identical 30, import-only 14, modified 19, new 10 and HEAD identical 29, import-only 14, modified 20, new 10, which is the "29 byte-identical, 14 import-only, twenty modified, ten new, 30 with fork logic" text, and the 115 to 114 and 28 to 29 test-tree move is consistent with `DebeziumRecordConvertorTest` going from byte-identical at gg8 to differing at HEAD.

(g) Pass. In FORK-DELTA, row 75 reads `v1.7.0_gg9`, the recount row reads 29 and 34 and 20, the raw-numbers table and both `v1.7.0_gg9` commands carry the gg9 line, the gg8-to-gg9 paragraph is present, the gate-totals sentence reads 2352, 2955 and 225 (225 equals the recounted anchors rows), and the gg9 release paragraph names `pre-v1.7.0_gg9`. The gg8 clauses that said "not yet published" and "Unreleased" now say the gg8 publication date and merge `3f09b98d`. The per-row residual count (four in Known cost 13, the fourth belonging to the Keeper state provider) is consistent with item 13.

(h) Pass. The CHANGELOG from the line `# 1.7.0_gg8, 2026-11-06` (line 42) to the end is byte-identical to `git show v1.7.0_gg8:CHANGELOG.md` (`cmp` clean), so every released section is unchanged, and line 1 reads `# 1.7.0_gg9, Unreleased` by rule. The CHANGELOG checker reports the heading, the `Bug Fixes` and `Improvements` order and no identifier. No line of the section exceeds 125 characters.

(i) Pass, with a note. The hygiene helper reports 0 hits for the CHANGELOG and for all six source files; its one hit in FORK-DELTA is the word "stand-in" in a pre-existing row (also present at gg8). The id scan reports 0 planning identifiers in the CHANGELOG and 660 in FORK-DELTA, the deliberate figure. The new FORK-DELTA row 69 and the new `InsertTimeoutHelpTextPinUnitTest` evidence strings (`D-13`, `D-14`) follow the existing identifier convention of those files and fall inside deferred decision A-1; no host, connector or deployment name appears in any added line.

(j) Pass, with WR-04. Commit 315f5de1 changed two lines of `docs/ROLLOUT-v1.7.0_gg8.md`. WR-20 (the row on the JSON route rolled back to `v1.7.0_gg7`) says the changelog of `v1.7.0_gg7` records the residual as not measured only in its history sections for the 1.7.0_gg4 to 1.7.0_gg6 releases. In the gg7 tag copy of the CHANGELOG the "not measured" sentence on the `insertFormat=json` route occurs only in the 1.7.0_gg4 section and not in the 1.7.0_gg7 section itself, so "only in history sections" is true and the gg4 to gg6 range is looser than necessary but not wrong. WR-21 (row T9) says the help text's clause on token reuse and dropping duplicates states the drop without the condition of row T8; this is accurate for the gg8 jar, whose help text ended "in exactly-once mode the retry reuses insert_deduplication_token and ClickHouse drops duplicates", and "27 cases on this tree" recounts (17 required phrases, 4 kept, 5 retired, 1 type-and-default case at the gg8 tag). The unconditional-deduplication clause is superseded by the gg9 help text (H18, H19, H20 and the retired phrase "and ClickHouse drops duplicates"). Row T8 itself is imprecise for gg8 and goes to the user as WR-04.

(k) Pass. No added line in the CHANGELOG section or in the FORK-DELTA diff tells anyone to empty, truncate, wipe or drop a table or any data; the only rollback statement is the `_version` consequence (after deploy new MySQL values for a binlog file sequence of at least 1 are at least 2^40, so a rolled-back jar's later events lose to rows written at or above 2^40), which matches the arithmetic in (b).

(l) Fail, because of WR-03. `VERSION` (`v1.7.0_gg9`), the `VERSION` row of `.planning/scripts/fork-anchors.txt`, the CHANGELOG heading and FORK-DELTA agree on the version; the rollback target `pre-v1.7.0_gg9` (local tag, `3f09b98d`, the published `v1.7.0_gg8` merge) agrees between FORK-DELTA and the evidence; the change set is the same three items in the CHANGELOG preamble, FORK-DELTA row 69 and item 13 and 14, and the release paragraph; the client scope (the progress-header limit is client V2 with `async=false`; the `_version` rule and `close(partitions)` are client-independent) agrees. FORK-DELTA item 14 still states the opposite of the help text on the `exactlyOnce=false` redelivery, and the gg8 note row T8 does the same for the old release.

(m) Pass. No gg9 text says "not yet published" or "Unreleased" (apart from the CHANGELOG heading by rule), none names a SHA of the gg9 merge (the only SHA in the gg9 paragraph is `3f09b98d`, the published gg8 merge), and the release paragraph and line 5 use the form that stays true after the push ("the tree that `VERSION` names at the merge", "is published from `sync/v1.7.0` by a non-force merge"). The fork-anchors file reads 225 rows, each with its count recomputed against the working tree and none mismatched, including the `} finally {` row moved from 1 to 2 and the TMO and LIF rows added for this release.

## Round 2

reviewer_agent_id: a0b94d49fa9e08ae5

Scope: `git diff 80972b13 HEAD -- CHANGELOG.md docs/FORK-DELTA.md`, which is three changed lines of `docs/FORK-DELTA.md` (row 69, item 13, item 14) and no change to `CHANGELOG.md`. No Critical or Warning finding. Each rewritten sentence was checked against the code or the Phase 50 evidence and matches it, and the document agrees with itself on the three points. The deferred round 1 findings (WR-01, IN-01, IN-02, WR-04) are not carried forward as new items, and no new finding was filed.

Checks behind that result:

- Round 1 WR-02 (item 13), resolved. The new clause reads "three of its cases, the strategy-close case and the AT_LEAST_ONCE_BUFFERED and EXACTLY_ONCE_BUFFERED rows of the shipped-strategy case, were red on the unchanged tree and green after the fix; the DIRECT row passes either way because that strategy buffers nothing". Phase 50 E-05 records `tests=14 failures=3` for `ClickHouseSinkTaskStopUnitTest` on the unchanged tree and expects exactly `proxyRemovalFailureStillClosesTheDeliveryStrategy` and `proxyRemovalFailureStillDropsTheBufferedRecordsOfEachShippedStrategy`; the test source has `Shipped.DIRECT` skip the buffered-record assertion (lines 335 and 370). Three failures, the named case plus the two buffered rows, equal the three the sentence names. The sentence after it ("The case where both the removal and the strategy's `close` throw is not pinned") is unchanged and still true.
- Round 1 WR-03 (item 14), resolved. The sentence now reads "With `exactlyOnce=false` the redelivery inserts the batch again under the same `insert_deduplication_token` unless `ignorePartitionsWhenBatching=true` (then no token is sent), and the server drops it only when the table keeps a deduplication log; with `exactlyOnce=true` the retry reuses the token (read from the code)". `QueryIdentifier.getDeduplicationToken` returns null only for partition -1, which only the two-argument constructor sets, and `Processing.doInsert(List)` (line 88, called from `doLogic` line 146 inside the `!exactlyOnce && ignorePartitionsWhenBatching` branch) is its only user; every range insert (lines 62, 170 to 249) passes the offset range. The same item later says the server drops a retried batch only when the table keeps a deduplication log, and states the `v1.7.0_gg8` text said "drops duplicates". No other "a duplicate" outcome statement remains in item 14; the last occurrence is the re-open trigger "a duplicate traced to a timed-out insert", which is a trigger, not a claim. The `non_replicated_deduplication_window` default of 0 matches the help text at `ClickHouseSinkConfig.java:836-847` and the CHANGELOG improvement bullet, so item 14, the help text and the CHANGELOG bullet say the same thing and the gg9 CHANGELOG bullets do not contradict the rewritten item.
- Round 1 WR-01 known limit (row 69). The added sentence quotes the string "injects _version (from source.lsn / gtid / change_lsn)", which is byte-for-byte the text at `ClickHouseSinkConfig.java:795`, and "does not mention the binlog file and position rule" is true. The string is the one place the fix is deferred; the sentence records it and states that the string was not changed in this release. FORK-DELTA, the CHANGELOG and `fork-anchors.txt` hold no row that counts the changed lines (the anchors file has no `docs/` or `.md` path), so no anchor count moves; the file still holds 225 rows. The sentence sits in the "why" column before "Fork-only: not upstream-merged. If upstream fixes it, drop this row", which stays coherent.
- Document agreement. `pre-v1.7.0_gg9` and `Unreleased` each occur once in FORK-DELTA (unchanged), "not yet published" occurs 0 times, and the gate totals 2352, 2955 and 225 are unchanged. The CHANGELOG from the `# 1.7.0_gg8, 2026-11-06` line to the end still compares byte-identical to the `v1.7.0_gg8` tag.

round: 2 findings: 0

## Mandated confirmations (REV-01)

(a) Pass, unchanged. `CHANGELOG.md` has no change since round 1, so every bullet is still read against its pin: the `_version` bullet by `DebeziumRecordConvertorTest` (packing rule with `BINLOG_POS_BITS = 40`, the 2^24 and 2^40 guards, the GTID and `source.pos` fallbacks, the PostgreSQL `lsn` precedence), the `close(partitions)` bullet by `ClickHouseSinkTaskStopUnitTest`, the help-text bullet by `InsertTimeoutHelpTextPinUnitTest` with the parenthetical default of 0 honestly excepted. Every `Pinned by` class exists. The closing statement that failover and Rollback "follow from the rule and are not pinned" is accurate.

(b) Pass, unchanged. `extractMySqlBinlogVersion` is not touched by the round 2 commits. `(seq << BINLOG_POS_BITS) | pos` with 40 position bits and a file sequence below 2^24 packs at most `2^64 - 1`, and the row 69 text ("the sequence is below 2^24 and the position below 2^40, so the value fits UInt64") matches it. The Rollback consequence in row 69 (sequence of at least 1 gives at least 2^40) is untouched and correct.

(c) Pass, unchanged. The row 69 order is still Postgres `lsn`, the binlog rule, the GTID sequence, `pos`, SQL Server, 0, the same as `extractVersion`, the CHANGELOG and the Javadocs.

(d) Pass, and the round 1 qualification is lifted. FORK-DELTA item 13 now states the measured result of E-05 (three of 14 red on the unchanged tree: the strategy-close case and the AT_LEAST_ONCE_BUFFERED and EXACTLY_ONCE_BUFFERED rows; the DIRECT row passes either way), which equals the evidence and the test source. The `close(partitions)` code is `onPartitionRemoved` in a `try` and the strategy `close` in the `finally` (the file still holds 2 `} finally {` lines, equal to the fork-anchors row). The both-throw case is still stated as not pinned.

(e) Pass, and the round 1 qualification on FORK-DELTA is lifted. Item 14 now agrees with the help text, `QueryIdentifier.getDeduplicationToken`, `Processing.doLogic` and `DedupTokenRetryLiveTest` on `insert_deduplication_token`: a token in every mode except `exactlyOnce=false` with `ignorePartitionsWhenBatching=true`, a drop only when the table keeps a deduplication log (`ReplicatedMergeTree` within its window, or `MergeTree` with `non_replicated_deduplication_window` above 0, which is 0 by default). The row 69 known limit quotes the help text of `debeziumCDCEnabled` exactly, and the remaining part of the round 1 residual (a `clickhouseSettings` value for `insert_deduplication_token` overrides the token) is still not contradicted by any text. The gg8 note row T8 remains the user's decision.

(f) Pass, unchanged. The round 2 commits change the prose of three FORK-DELTA lines and no number: the gg8-to-HEAD counts (6 files, 384 and 34; 3 files, 80 and 18 in `src/main`; 3 files, 304 and 16 in `src/test`), the recount (29 byte-identical, 14 import-only, twenty modified, ten new, 30 with fork logic) and the gate totals 2352, 2955 and 225 are unaffected.

(g) Pass, unchanged. FORK-DELTA still names `v1.7.0_gg9` in row 75, the recount row, the raw-numbers table, both commands, and the gg8-to-gg9 paragraph, and the release paragraph still names `pre-v1.7.0_gg9`. The `v1.7.0_gg8` clauses give its publication date and merge `3f09b98d`, and "not yet published" occurs 0 times.

(h) Pass, unchanged. CHANGELOG line 1 reads `# 1.7.0_gg9, Unreleased` by rule, and the text from `# 1.7.0_gg8, 2026-11-06` to the end is byte-identical to `git show v1.7.0_gg8:CHANGELOG.md` (`cmp` clean). `git diff 80972b13 HEAD -- CHANGELOG.md` is empty.

(i) Pass. The added text of the three round 2 lines contains no host, connector or deployment name and no new planning identifier; the quoted help-text string and the test names are code identifiers, and the identifier convention of the file (the 660 deliberate hits) is unchanged. No new hygiene hit is expected from the words added.

(j) Pass, unchanged, with the WR-04 routing standing. `docs/ROLLOUT-v1.7.0_gg8.md` is untouched since 315f5de1, so WR-20 and WR-21 read as in round 1: WR-20 is true as written (the gg7 CHANGELOG records the residual as not measured only in its history sections), and WR-21 is accurate for the gg8 jar. The deferral of row T8 is the user's decision and is not re-filed.

(k) Pass. No added line in any round 2 commit tells anyone to empty, truncate, wipe or drop a table or any data. Item 14 describes a timed-out insert that is not rolled back and a retried batch that the server drops only when the table keeps a deduplication log; neither is a data instruction.

(l) Pass, which reverses the round 1 Fail. `VERSION` (`v1.7.0_gg9`), the `VERSION` row of `.planning/scripts/fork-anchors.txt`, the CHANGELOG heading and FORK-DELTA agree on the version; the rollback target `pre-v1.7.0_gg9` agrees between FORK-DELTA and the evidence; the change set is the same three items in the CHANGELOG preamble, FORK-DELTA row 69 and item 13 and 14, and the release paragraph; and FORK-DELTA item 14 no longer contradicts the help text or the CHANGELOG bullet on the `exactlyOnce=false` redelivery.

(m) Pass, unchanged. No gg9 text says "not yet published" or "Unreleased" apart from the CHANGELOG heading by rule, none names a SHA of the gg9 merge, and the fork-anchors file still holds 225 rows (the round 2 commits touch only `docs/FORK-DELTA.md`, which has no anchor row).

---

_Reviewed: 2026-11-07T21:45:00Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_

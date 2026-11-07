# Phase 50: Help Text, Partition Close & Document Fixes - Pattern Map

**Mapped:** 2026-11-07
**Files analyzed:** 8
**Analogs found:** 8 / 8 (all analogs are git-tracked; verified with `git ls-files`)

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkConfig.java` (help string only, ~lines 841-872) | config | request-response (doc string) | itself, Phase 46 rewrite of the same string | exact |
| `src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTask.java` (`close`) | sink task lifecycle | event-driven | `ClickHouseSinkTask.stop()` same file, lines 180-194 | exact |
| `src/test/java/.../sink/InsertTimeoutHelpTextPinUnitTest.java` | test | transform (string pin) | itself (`Phrase` records, `REQUIRED_PHRASES`, `RETIRED_PHRASES`) | exact |
| `src/test/java/.../sink/ClickHouseSinkTaskStopUnitTest.java` (cases added, or sibling class) | test | event-driven | itself (reflection seam, `CountingStateProvider`, `Harness`) | exact |
| `.planning/scripts/fork-anchors.txt` | config (gate) | batch | rows at lines 254-256 (help text) and 260-262 (`stop()` finally) | exact |
| `CHANGELOG.md` (new `# 1.7.0_gg9, Unreleased`) | docs | n/a | gg8 section format; `git show 15aa445f -- CHANGELOG.md` | role-match |
| `docs/FORK-DELTA.md` (lines 5, 39, 48, 55, 69, 251, 253, 259, new gg9 paragraph after ~319) | docs | n/a | existing gg8 paragraphs in the same file | role-match |

## Pattern Assignments

### `ClickHouseSinkTask.java` `close(Collection<TopicPartition>)` (lifecycle, event-driven)

**Analog:** `stop()` in the same file, lines 180-194 (the shape LIF-01 gave `stop()` in gg8).

```java
        try {
            if (deliveryStrategy != null) {
                deliveryStrategy.stop();
            }
        } finally {
            if (this.proxySinkTask != null) {
                this.proxySinkTask.stop();
            }
        }
```

Apply to `close()` (lines 160-169). Keep the order: proxy removal in the `try`, strategy close in the `finally`. Add no `catch` and no comment citing requirement IDs (`SourcePlanningIdGuardUnitTest` scans `src/main`). Use the target shape in RESEARCH Pattern 1. The diff must be only this `try`/`finally`; anything more stops for a user decision.

### `ClickHouseSinkConfig.java` help text (config doc string)

**Analog:** the current literals at `ClickHouseSinkConfig.java:841-843` and `:858`. Edit only these two clauses and leave the client V1 sentences (849-857) alone.

- Clause at line 843 currently reads `"in exactly-once mode the retry reuses insert_deduplication_token and ClickHouse drops duplicates. "`. Use the RESEARCH "Proposed wording (TMO-02)" literals.
- Sentence at line 858 currently reads `"What it does not bound. On client V2, an insert whose batch has been sent ..."`. Use the RESEARCH "Proposed wording (TMO-01)" sentence.
- Keep every anchored phrase inside one source literal, because anchors count per source line. Each literal must end with `". " +`.

### `InsertTimeoutHelpTextPinUnitTest.java` (test, string pin)

**Analog:** itself. Structure (lines 34-120):

```java
private record Phrase(String id, String text, String evidence) {}
private static final List<Phrase> REQUIRED_PHRASES = List.of(new Phrase("H0", "...", "..."), ...);
private static final List<String> KEPT_PHRASES = List.of("RetriableException", "insert_deduplication_token", ...);
private static final List<String> RETIRED_PHRASES = List.of("wait for a single ClickHouse insert response", ...);
```

Edits, in this order:
1. Edit the pin first and record it RED.
2. Rewrite the row with id `"H5"` to the TMO-01 text.
3. Add `H18` and `H19` rows (an optional `H20` row is also possible).
4. Append the old H5 text and `and ClickHouse drops duplicates` to `RETIRED_PHRASES`. Only add to the list. Do not drop or loosen any assertion.

Expected count after the edits is 31 cases (27 now).

### `ClickHouseSinkTaskStopUnitTest.java` (test, event-driven, no Mockito)

**Analog:** itself (lines 40-44, 126-200).

- Reflection seam: `setField(task, "proxySinkTask", proxy)`, `setField(task, "deliveryStrategy", strategy)`, and the `stateProvider` field.
- `Harness.useStrategy(DeliveryStrategy)` injects a stub strategy.
- `CountingStateProvider extends InMemoryState`: add `removeCalls`, a `removeFailure` field and an `onPartitionRemoved` override that throws it when set.
- `shippedStrategy(Shipped, Harness)` builds the real buffered strategies. Use it for the "buffered records dropped" case.
- `Harness implements AutoCloseable` and unregisters the MBean, so a case that never calls `stop()` leaks nothing.

Use the cases and the skeleton in RESEARCH "Pin design" and "Code Examples". The proxy-throws case and the two buffered-strategy cases must be RED on the unchanged `src/main`. Run `testUnit --rerun` with `DOCKER_HOST=unix:///nonexistent.sock` and record the result before the fix. Do not pin the both-throw outcome. If cases are added to this class, item 13's "seven cases" wording must change.

### `.planning/scripts/fork-anchors.txt` (gate rows)

**Analog:** lines 254-256 (help text) and 260-262 (`stop()`). Format is a tab-separated line `path<TAB>pattern<TAB>count<TAB>backs-ID`, preceded by a `# Phase NN (v1.7.0_ggN): ...; rows land in the commit that changes the code` comment.

```
src/main/java/.../sink/ClickHouseSinkTask.java	} finally {	1	LIF-01
src/main/java/.../sink/ClickHouseSinkTask.java	this.proxySinkTask.stop();	1	LIF-01
```

- In the `close()` commit, change `} finally {` from 1 to 2 and add `proxySinkTask.onPartitionRemoved(partitions);` 1 and `deliveryStrategy.close(partitions);` 1 (LIF-01). That is +2 rows.
- In the help-text commit, add the three rows from RESEARCH (TMO-01, TMO-02 x2): +3 rows.
- The count change goes in the same commit as the code. Expected `anchor_rows=225`, from 220 now.

### `CHANGELOG.md` and `docs/FORK-DELTA.md`

**Analog:** the gg8 section format (`# 1.7.0_gg8, Unreleased` with `## Bug Fixes` and `## Known Issues`, from commit `15aa445f`) and the existing gg8 paragraphs.

- The CHANGELOG must scan 0 hits with `49-id-scan.py`.
- Do not name the quick task or `UP-870` in the CHANGELOG. Name upstream #870 and `DebeziumRecordConvertorTest`.
- Do not edit the published gg8 section.
- FORK-DELTA edits:
  - Line 5: `will be created` becomes `were created`.
  - Line 39: change "five" to four residuals, with the Keeper state provider as the only other.
  - Line 69: delete `quick task 261107-2v4` and keep `UP-870`.
  - Line 251 (item 13): replace the residual sentence and fix the "seven cases" wording.
  - Lines 48, 55, 251, 253, 259: reword without older identifiers. Confirm the scoped acceptance with the user first (Open Question 1).
  - Add a gg9 paragraph after ~319, written as plain state (no "will be", no "Unreleased").

## Shared Patterns

### Docker-free pins
**Source:** `ClickHouseSinkTaskStopUnitTest.java` reflection seam.
**Apply to:** every new test. Use no Mockito, hand-written stubs, and run under `testUnit --rerun` with Docker unreachable.

### Red-first, then fix, in one commit
**Source:** the `fix(47-01)` precedent (commit `796c75fa`).
**Apply to:** the help-text commit and the `close()` commit. Each is its own revert unit and carries its anchor rows.

### Planning identifiers kept out of `src/main`
**Source:** `SourcePlanningIdGuardUnitTest`. Test files are not scanned.

### No global `spotlessApply`
It rewrote about 48 unrelated files before. Run `spotlessCheck` and read only the touched files.

## No Analog Found

None. Every file has a same-file or sibling analog.

## Metadata

**Analog search scope:** `src/main/.../sink`, `src/test/.../sink`, `.planning/scripts`
**Files scanned:** 5 read directly, plus RESEARCH.md lines 1-436
**Pattern extraction date:** 2026-11-07

# Project Retrospective

*A living document updated after each milestone. Lessons feed forward into future planning.*

## Milestone: v1.2.9_gg4-tests — Fork Test Coverage

**Shipped:** 2026-09-18
**Phases:** 5 | **Plans:** 16 | **Tasks:** 45 | **Commits:** 110 | **Timeline:** 4 days (2026-09-15 → 2026-09-18)

### What Was Built

- A test harness that made the suite usable: one shared ClickHouse `latest` container per test JVM fork (down from one per class), a fresh database per test class, an `@AfterEach` MBean leak sweep, UTF-8 test helpers, and a Docker-free `testUnit` task kept out of `check`.
- Full unit coverage for all four fork SMTs — `TableOperationFilter` 9→26 tests, `ConvertToMapOrJson` 13→37, `HeadersToValue` 2→25, `HeaderToValue` 2→24 — plus one sink-level landing test per SMT proving records reach ClickHouse through the real insert path.
- Coverage from zero for `targetTableFilter`, `describeTable` sub-column skipping, `JSON`/`JSON(...)`/`Dynamic` type mapping and round-trips, `jsonInsertColumns`, JMX MBean naming, and `async_insert` pass-through.
- Seven production bug fixes, each in the phase whose tests exposed it; suite grew 187 → 371 tests, all green.
- CI rewritten to a single `latest` × V2 job on current action tags, publishing JaCoCo coverage to the job summary via a checked-in stdlib-only renderer, verified green on the pushed SHA.

### What Worked

- **Writing the test before deciding whether there was a bug.** The "fixed if broken" convention in REQUIREMENTS.md meant every fix started from a RED test proving the defect, not from a code reading. All seven fixes landed with a failing-then-passing test attached. The D-11 non-ASCII describe-reader bug, deferred from Phase 1, was reproduced by a Phase 3 test before the fix was written.
- **Bug fixes living in the phase that found them.** No separate bug-fix phase meant no queue of findings going stale. Phase 2 found four SMT bugs and fixed four SMT bugs.
- **Blocking-human checkpoints on out-of-scope production changes.** Fired three times and was right all three: the `ClickHouseWriter` MAP-branch fix (approved), the R-01 silent data loss (deliberately pinned, not fixed), and the one-way public push (approved after a credential scan of the actual delta). An autonomous agent would have "fixed" R-01 and broken production pipelines.
- **Parallel independent test tracks.** Phases 2, 3, and 4 depended only on Phase 1 and not on each other, so file ownership could be assigned per-plan and waves ran genuinely in parallel (Phase 4 ran all three plans at once; only 04-03 touched `src/main`).
- **Typed read-back over row counts (D-14).** Directly caught what a `countRows` assertion would have missed — a `JSON` column holding the wrong nested value, a `Dynamic` column holding `42` as a `String`.

### What Was Inefficient

- **The `TESTCONTAINERS_HOST_OVERRIDE="null"` environment bug cost a whole phase's worth of confusion.** Phase 1's "baseline" was not actually red — the shell was breaking Ryuk. It was only diagnosed as an environment artifact after real investigation. Setting `build_command`/`test_command` in `config.json` fixed it permanently, but that happened in Phase 3, two phases late.
- **`workflow.test_command` and `test_gate_timeout` unset until Phase 3.** Until then the post-merge and regression gates ran `true` — they were passing vacuously. Every phase gate before Phase 3 was weaker than it appeared.
- **Escape-literal handling in the editing toolchain.** Phase 2 lost time to `\uXXXX` escape text being silently decoded into real non-ASCII bytes on write. The workaround (build the string from `int[]` code points at runtime) is now the established pattern, but it was discovered by debugging a mysterious test failure.
- **A stale per-plan commit ledger from a superseded milestone** (`.git/gsd-plan-head-before-02-03`) would have attributed 48 unrelated commits to one plan. Caught by hand, not by tooling.
- **Verification staleness across sequential phases.** Phases 1–4 all ended `passed`, then all read stale at milestone close because later phases legitimately edited files those verifications covered. Benign, but it forced an `override_closeout` on a milestone that was in substance fully verified.

### Patterns Established

- **`ClickHouseBase` contract:** shared container per fork, per-class database, inherited `@Tag("clickhouse")`, MBean sweep, `uniqueConnectorName(TestInfo)`. New sink-task tests must create their tables before `start()` — `ClickHouseWriter.start()` fails against an empty database.
- **The stale-schema-cache guard shape.** `HeaderToValue` and `HeadersToValue` had the identical lazily-cached `valueSchema` bug. The fix (a `sourceSchema` field plus reference comparison) was written once and then applied verbatim to the second class. Treat it as a template if a third SMT caches a derived schema.
- **Snapshot client-v2 `GenericRecord` rows during iteration.** It is a mutable, reused row view; collecting references into a list yields N copies of the last row. Documented as a Javadoc on the `allRows` helper after a full false-positive pass/fail cycle.
- **A checked-in stdlib-only script beats a marketplace action** for anything a repo can compute itself. `jacoco_summary.py` imports `os`, `sys`, and `xml.etree.ElementTree` — no third-party supply-chain surface for markdown formatting, and it writes `GITHUB_STEP_SUMMARY` directly rather than through a `tee` pipeline that would hide failures under `bash -e` without `pipefail`.
- **Attribute a CI run by the pushed commit's own `head_sha` + workflow `path`, asserting exactly one match.** "Most recent run on the branch" can credit an unrelated push's green result to your work.

### Key Lessons

1. **Verify the environment before believing a red baseline.** A broken `TESTCONTAINERS_HOST_OVERRIDE` looked exactly like a broken test suite. Check the harness before concluding anything about the code.
2. **Set the real `test_command` in `config.json` on day one.** A gate running `true` is worse than no gate — it reports success. Two phases shipped behind vacuous gates before this was noticed.
3. **Pinning a bug is a legitimate outcome, and sometimes the right one.** R-01 is real silent data loss, and fixing it would break every pipeline running explicit JSON behind a Struct converter. The labelled test makes the loss suite-detectable so a rebase cannot change it unnoticed — that was worth more than a fix nobody could deploy.
4. **Coverage work finds bugs in proportion to how specifically you assert.** The seven fixes came from typed read-back, non-ASCII fixtures, and repeated-`configure()` cases — never from a row count or a smoke test.
5. **"Stale" verification is structural in sequential phases, not a quality signal.** Any phase whose files a later phase edits will read stale at close. Either re-verify at close or expect an `override_closeout`; don't read it as a failure.

### Quality Observations

- Code review ran on all five phases: **0 critical findings across the milestone**, 13 warnings, 8 info. Every warning was triaged; nine became tracked follow-ups, none blocked a phase.
- Final suite: 371 tests, 0 failures, 0 errors, 7 pre-existing skips — green locally and in CI (run `35317272594`).
- `src/main` changes across the whole milestone: seven targeted bug fixes plus one behavior-preserving `buildMBeanName` extraction. The rebasability constraint held.
- One caveat on that constraint: `.planning/` is tracked in this repo (`commit_docs: true`), so an upstream sync will carry 80+ planning files through the merge.

---

## Milestone: v1.6.0_gg1-sync — Upstream v1.6.0 Sync

**Shipped:** 2026-10-07
**Phases:** 6 | **Plans:** 24 | **Tasks:** 63 | **Commits:** 170 first-parent (751 with the merged upstream history) | **Timeline:** 20 days (2026-09-18 → 2026-10-07)

### What Was Built

- A 581-commit upstream merge (`v1.2.9` → `v1.6.0`) landed as one purely mechanical commit. All 40 conflicted paths were byte-identical to upstream, checked by a committed, self-testing invariant script, with a generated per-path `MERGE-CHECKLIST.md` as the gate for every later phase.
- Upstream's version-catalog build (Gradle 9.6.1, Testcontainers 2.0.5, `testFixtures`) adopted wholesale, with the fork's six build additions re-applied on top.
- Every fork behaviour re-applied by intent onto upstream's rewritten code: `Type.DYNAMIC` and its fail-fast, `targetTableFilter`, the describe sub-column skip, JMX `connector=<name>` (re-plumbed into upstream's new naming owner), the metadata-free JSON path (KEEP), `jsonInsertColumns`, and the shared-container test harness.
- Suite at 663 tests on ClickHouse `latest` (26.9.12.8) × V2, 0 failures, 18 named skips. CI green on the published SHA. `custom_build` published as a non-force `--no-ff` merge tagged `v1.6.0_gg1`, with a rollback tag.
- `docs/FORK-DELTA.md`: a grep-confirmed ledger of what the fork still patches and what it retired.

### What Worked

- **The previous milestone's suite paid for itself.** It was written to make a rebase safe, and it was the acceptance gate here. It caught fork behaviours that disappeared with no conflict marker and no compile error — the risk the research had flagged as six silent vanishings, which turned out to be seven.
- **Mechanical merge first, intent second.** A byte-identity invariant on commit 1 turned each re-applied fork behaviour into its own small, reviewable diff against upstream. Without it, those judgement calls would have been buried in a 500-file merge commit.
- **Re-plumbing onto upstream's shape instead of restoring the fork's.** JMX naming went into `SinkTaskStatistics`, the harness contract was re-derived over `@TestInstance(PER_CLASS)`, and `targetTableFilter` went onto `showTables*`. Each choice shrinks the conflict surface of the next sync.
- **Blocking-human checkpoints on irreversible or contested calls.** Three fired: the JSON path KEEP/DROP decision (made on evidence from the merged code), the one-way publication, and the D-17 fix-before-publish. The executor also refused, correctly, to act on an approval relayed by another agent.
- **Rehearsing CI on a scratch branch before publishing.** Run `37617508949` proved the workflow end-to-end before anything touched `custom_build`.

### What Was Inefficient

- **A silent default reversion went unseen for four phases.** The merge reverted `CLICKHOUSE_VERSION_DEFAULT` to `25.8.18.1`, and CI pinned the version in its job environment, so local and CI both looked green. Phases 8 and 9 closed against a server the milestone does not claim to test. Phase 10 found it, and Phase 11 removed the CI pin that masked it.
- **The mechanical merge dropped more than the plan expected.** Twelve fork test files lost their `ClickHouseBase`/`ClickHouseTestHelpers` dependencies, which surfaced as a compile gap mid-Phase 7. The planned carve-out was four items.
- **Server drift arrived during the milestone.** ClickHouse `latest` moved to 26.9 with a ZSTD default that client `0.9.6` cannot decode. That added a gap-closure plan (11-08) to the publishing phase. Testing against a floating tag means accepting this.
- **The publication gate needed manual orchestration.** The tag push cancelled the branch run on the same SHA, CI-06's locator had to be narrowed after the fact, and the approval had to be re-confirmed at UAT.
- **Verification staleness again.** Phases 6–10 all read stale at close, for the same structural reason as last milestone, so this was a second `override_closeout`.

### Patterns Established

- **Upstream sync recipe:** permanent `upstream` remote → rollback tag → scratch branch → one mechanical merge commit with a byte-identity invariant → generated per-path checklist → re-apply by intent, one bisectable commit per behaviour → full suite on `latest` → scratch CI rehearsal → human-approved non-force `--no-ff` merge.
- **Pin defaults Docker-free.** `ClickHouseVersionDefaultUnitTest` and `NewUpstreamConfigDefaultsUnitTest` catch silent default changes in `testUnit`, without a server.
- **No version pins in CI's job environment.** CI should run the code defaults, so the unit test pinning them is the single source of truth.
- **Two-run acceptance gates must bust Gradle's cache.** Use `--rerun`, or the second run just replays the first one's results.
- **Recorded Facts beside the checklist.** Free wins, triage outcomes and accepted costs live as numbered facts in `MERGE-CHECKLIST.md`, citing commands re-run at execution time.

### Key Lessons

1. **A merge's most dangerous changes are the ones that compile.** Seven fork behaviours vanished with no marker and no error. Only a suite asserting on them, run against the right server, caught them.
2. **Check what the gate is actually testing against.** A green run on the wrong ClickHouse version is worse than a red one. Pin the default with a test, and keep CI from overriding it.
3. **Prefer upstream's shape even when restoring the fork's is easier.** Every re-plumb onto upstream's owner is one less conflict next time. Where the fork had to diverge, writing it down in `FORK-DELTA.md` is what makes the next sync tractable.
4. **A floating `latest` tag means server drift can land mid-milestone.** Budget a gap-closure slot in the final phase.
5. **One-way publication needs its own CI hygiene.** Branch and tag pushes at one SHA must not share a cancel-in-progress concurrency group, or "exactly one green run" stops being checkable.

### Quality Observations

- Code review ran on all six phases: **4 critical findings, all fixed**. They were the fail-open invariant script (Phase 6), two in Phase 7, and the `auto.evolve` guard gap (Phase 9). Warnings and info findings were triaged, and 9 new follow-ups were carried into PROJECT.md → Active.
- Security audits completed for all six phases, with 0 open threats at close.
- Final suite: 663 tests, 0 failures, 0 errors, 18 named skips, green locally and in CI (run `37619434848`).
- `src/main` changes beyond re-applying fork behaviour: one, the D-17 `lz4` default. The fork delta shrank by files (93→84 wide, 32→30 `src/main`) while insertions grew (8,401→9,476), mostly tests.

---

## Milestone: v1.7.0_gg1-sync — Upstream v1.7.0 Sync & Follow-up Hardening

**Shipped:** 2026-10-10
**Phases:** 4 | **Plans:** 25 | **Tasks:** 55 | **Commits:** 153 first-parent (175 with the merged upstream history) | **Timeline:** 4 days (2026-10-07 → 2026-10-10)

### What Was Built

- Upstream `v1.7.0` was merged as one mechanical commit (`54e63648`, zero authored lines), behind an invariant script now parameterised by `PRE_TAG`/`UPSTREAM_REF` and a 39-row fork-anchor grep. A per-hunk checklist covers the auto-merged hunks in fork-touched files.
- Three silent merge hazards were resolved by intent:
  - D-17 is retired onto upstream's `setCompressionMethod`.
  - Upstream #820's null-Map bytes are reachable, because the fork's MAP guard is now scoped to `Nullable`.
  - The build has a single LZ4 rule.

  `KeeperStateProvider`'s new state read is proven by a restart test.
- R-01's silent data loss is fixed by routing through a new `MetadataFreeJsonWriter`, which a live twin-table matrix proves at parity with RowBinary. Debezium `Timestamp`/`NanoTimestamp` are fixed on that route too.
- RowBinary nested-null rules: values round-trip, coerce to empty, or fail loudly with a data-free `DataException`. Plus 13 further metadata, config and test-debt fixes.
- Five dependency bumps, each in its own commit. lz4-java went to `1.12.0`, past the advisory floor. CI runs once per SHA, compiles integration sources and reports its fork count.
- `v1.7.0_gg1` was published after two full runs (830 tests) and a CI rehearsal. It shipped with a CHANGELOG section, a rewritten `FORK-DELTA.md` and an eight-item operator rollout checklist.

### What Worked

- **The sync recipe repeated at a fraction of the cost.** It took 4 days against 20 for v1.6.0. The mechanical-merge invariant, rollback tag, scratch-branch rehearsal and human-gated `--no-ff` publication all carried over unchanged. Parameterising the invariant script (`PRE_TAG`, `UPSTREAM_REF`) is what made it reusable.
- **Merge-line decisions were placed in the merge phase.** CMP, WRT-06/09, BLD-09/13 and EOS-01 lived in Phase 12 rather than in hardening. The hazards no conflict marker reveals were fixed before anything was built on top of them: the shadowed MAP guard, the duplicate LZ4 rule and the D-17 pin beside upstream's flag.
- **Mutation checks made pins trustworthy.** The EOS-01 restart test was seen red against the old read, the WRT-07 pin was seen red under a mutation, and the parity matrix was seen red under a Timestamp-encoding mutation. A pin that has never failed proves little.
- **Parity tests instead of hand-written expectations.** The twin-table matrix compares the JSON route to RowBinary on a live server. That removed a whole class of "what should it store?" debates and found the Debezium `Timestamp` gap.
- **Behaviour ledger as the source for release docs.** Phase 13 recorded every operator-visible change as it landed (L-01..L-22). Phase 15 wrote the CHANGELOG, FORK-DELTA and rollout prose from the ledger, without reconstructing anything.
- **CI hygiene fixed before it was needed.** CI-08 (branch-only trigger) landed in Phase 14. Phase 15's publication then produced exactly one run on the published SHA without any locator narrowing.

### What Was Inefficient

- **Review found a safety defect in the release docs after publication.** 15-REVIEW WR-01 showed that the rollout doc's `TRUNCATE` example erases other connectors' exactly-once state. The fix (`505e4981`) landed after `f328fd21` and was left unpublished. Release docs were reviewed after the publish gate rather than before it.
- **Verification staleness, third time.** Phases 12–13 read stale at close for the same structural reason as before. This was a third `override_closeout`.
- **A known defect was surfaced but not fixed.** The `Column` nullability defect (999.1) was found in Phase 13 research. It makes the new nested-null guards throw on legal `Nullable(Enum)`/`Nullable(Tuple)` slots. It shipped as a documented cost with a discovery WARN rather than a fix.
- **Requirements were narrowed mid-flight.** TYPE-08 (Int256 only) and JSONP-08 (evaluation order only) needed dated corrections in REQUIREMENTS.md. The requirement wording ran ahead of what was safe to change.

### Patterns Established

- **Parameterised invariant script.** `verify-merge-invariants.sh` takes `PRE_TAG`/`UPSTREAM_REF` and self-tests every check, so the next sync reuses it unchanged.
- **Behaviour ledger.** Every operator-visible change is numbered as it lands. Release docs are written from the ledger, not from memory.
- **Twin-table parity tests** for any alternative write route, checked against the reference route on a live server.
- **Seen-red mutation check** for every pin that guards a fix.
- **One attributable commit per dependency bump**, each with its own gate. Live-path bumps (Jackson, org.json) each get a full live run.
- **Publish on one branch, then push tags.** Push tags only after the published SHA's own run is green, then re-check that SHA for extra runs.

### Key Lessons

1. **Review release docs before the publish gate, not after.** Operator instructions can destroy state just as code can. Give them the same pre-publication review as code.
2. **The second sync is cheap only if the first one left tools behind.** The invariant script, merge checklist, FORK-DELTA and sync mechanics made a 4-day sync possible. Keep them current at every close.
3. **Write requirements as outcomes, with explicit scope boundaries.** Two narrowings would have been avoided if TYPE-08 and JSONP-08 had named their safe scope up front.
4. **A fix that routes around a defect should name what it doesn't cover.** The empty-CDC skip and the Nullable Enum/Tuple gap were recorded as knowingly open, which kept the release honest. Keep doing that.

### Quality Observations

- Code review ran on all four phases with **0 critical findings**: 13 warnings and 23 info in total. One warning was fixed in the milestone (13-REVIEW WR-02, Debezium Timestamp). The 15-REVIEW warnings were fixed locally in `505e4981` but are unpublished. The rest are deferred with reasons in each `REVIEW-DISPOSITION.md`.
- Security audits passed for all four phases with 0 open threats at or above the block threshold. T-13-19 and T-14-16 stay open below it.
- Final suite: 830 tests, 0 failures, 0 errors, 18 named skips. It was green twice locally and once in CI on the published SHA (run `38050860929`).
- `src/main` changes were all within decided scope: the R-01 routing and new writer, the nested-null rules, Int256 fail-fast, the DESCRIBE depth fix, `extractColumn` argument order, the `USERNAME` default, the operand swap, the Debezium Timestamp fix and the Nullable Enum/Tuple WARN. The fork delta grew (84→95 files wide) because of these changes.

---

## Milestone: v1.7.0_gg2-hardening — Follow-up Hardening & CI Hygiene

**Shipped:** 2026-10-14 (closed 2026-10-16)
**Phases:** 5 | **Plans:** 29 | **Tasks:** 59 | **Commits:** 217 (no upstream sync) | **Timeline:** 6 days (2026-10-10 → 2026-10-15)

### What Was Built

- The corrected gg1 rollout doc was published first, as docs-only `--no-ff` merges `537beb1f` and `be6b8861`. The `TRUNCATE` advice on the shared KeeperMap state table is gone. The item 8 rollback was rewritten so that it works on the published tip.
- CI hardening. `tests.yaml` runs on `ubuntu-24.04` with SHA-pinned Node 24 actions, a read-only token, a Gradle-reported fork count and a Dependabot `github-actions` entry, and a Docker-free guard pins all of it. Phase 17 also excluded the duplicate test-classpath lz4, asserted the LZ4 response leg, silenced the Lombok warning and pinned the NanoTimestamp row.
- Writer correctness:
  - the empty-CDC skip covers all four routes
  - a missing non-nullable value throws a column-naming, data-free `DataException`
  - message-less failures no longer become NPEs
  - DateTime parse logs no longer carry the raw value
- Backlog 999.1 closed. `Nullable(Enum8|Enum16)` round-trips through a one-line fix. `Nullable(Tuple)` round-trips through `DeclaredNullability`, which reads nullability from the declared type string. A live spike decided it, and review gap closure covered `SimpleAggregateFunction`.
- `v1.7.0_gg2` was published with `docs/ROLLOUT-v1.7.0_gg2.md`, whose every quoted query was run live. A live `DedupTokenRetryLiveTest` corrected the gg1 note's deduplication claim. The tree was gated by two 988-test runs and a CI rehearsal.

### What Worked

- **Last milestone's lesson was applied.** "Review release docs before the publish gate" shaped Phase 16, and Phase 20 reviewed everything it committed before the release gate (20-05). Both rollout docs were reviewed before they reached `origin`. 16-REVIEW WR-01 found a rollback step that hit 97 conflicts on the published tip. It was fixed and republished at Phase 16 UAT.
- **Spike-first go/no-go that could not hold the release.** The Enum half shipped either way. The Tuple spike ran a live twin-table matrix before any production code, and its `go` was decided at a gate on measured evidence.
- **Measure before you write prose.** `DedupTokenRetryLiveTest` showed that the gg1 note's "rows written twice" was wrong; the real risk is that old rows persist. Every query in the gg2 note was run against rows written by both gg1 and gg2 code.
- **Rehearse-then-publish, again with zero surprises.** A scratch push for one green run on the exact tip came first. The rollback tag went up before the merge, the release tag only after the merge's own run was green, and the scratch branch was deleted last. Exactly one run landed on the published SHA.
- **The milestone audit ran this time.** It passed: 26/26, integration 4/4, flows 3/3. That makes this the first close where the override rests only on stale digests, not on a missing audit.

### What Was Inefficient

- **Review gap closure in Phase 19.** CR-01 (`SimpleAggregateFunction(f, Nullable(T))` flipped to non-nullable) was found after the main fix landed. It took four more plans (19-07..19-10), so Phase 19 ran 10 plans. A wrapper-type matrix in the spike would have found it earlier.
- **Verification staleness, fourth time.** Phases 16–19 read stale at close because Phase 20 edited the docs and anchors they covered. It was again an `override_closeout`.
- **Review IDs were reused across re-runs.** A second Phase 19 review reused IDs of the first, so "WR-02" meant two different things, L-38 and vacuous assertions. Phase 20 had to write a disambiguation section into the close record.
- **A repository setting changed runtime behaviour after the release.** Switching the default branch to `custom_build` (the right call for Dependabot) also activated upstream's nightly `integrationTests.yaml`, which is red by inheritance. The consequence was not foreseen at the decision.

### Patterns Established

- **Docs-only early publication.** A path allow-list diff plus a tree-equality check replaces the merge-invariant script when no code moves.
- **Fail-open, total metadata passes.** `DeclaredNullability` wraps parse, pairing and assignment in one `try` and applies only once a whole root pairs. On failure it falls back with a metadata-only WARN that names the database and table, so a surprise can never corrupt a batch.
- **A close record as the hand-off artifact.** `20-MILESTONE-CLOSE-RECORD.md` holds every carried advisory with its reason, re-open trigger and owner. It also holds the post-publication manual-check outcomes in the user's words.
- **One branch per SHA, always.** Every push in this milestone (two docs merges, the CI-17 proof, the rehearsal and the release) produced exactly one run.

### Key Lessons

1. **Put wrapper and modifier types in the spike matrix.** `SimpleAggregateFunction`, `LowCardinality` and `Nullable` nest around the types a fix targets. The Tuple spike covered the targets but not their wrappers, and review found the gap.
2. **Never reuse a review ID for a different finding.** When a review is re-run, number new findings past the old ones, or prefix them by report. A reused ID makes "deferred" and "fulfilled" collide.
3. **Before changing a repository setting, list what it activates.** The default branch decides which `schedule:` workflows run and which Dependabot config applies. Check `.github/workflows/*` for `schedule:` triggers first.
4. **Verify claims in operator docs with a live test, not with reasoning.** Two consecutive milestones shipped a rollout claim that a live test later overturned.

### Quality Observations

- Code review ran on all five phases. The only critical was 19-REVIEW CR-01, found and fixed by gap closure in Phase 19. Final reports: 10 warnings and 15 info. Phase 16 is clean after its fixes. The rest are fixed or deferred with re-open triggers in each `REVIEW-DISPOSITION.md` and the close record.
- Security audits for Phases 16, 18, 19 and 20 verified with 0 open threats at or above the block threshold. In Phase 19, T-19-12 and T-19-26 stay open at medium because 19-REVIEW WR-01 and IN-04 limit their claims.
- Final suite: 988 tests, 0 failures, 0 errors, 18 named skips on `latest` 26.9.18.11. It was green twice locally, once on the rehearsal SHA and once on the published SHA (run `38587062864`).
- `src/main` changes were within decided scope:
  - the empty-CDC skip, the column-naming `DataException`, the null-message guards and the log masking (Phase 18)
  - the Enum one-liner and `DeclaredNullability` (Phase 19)

  The fork delta grew 95→119 files wide and 31→32 in `src/main`, mostly tests.

---

## Milestone: v1.7.0_gg3-hardening — Record-Data Exposure & Review Debt

**Shipped:** 2026-10-20 (closed 2026-10-21)
**Phases:** 4 | **Plans:** 23 (+ quick 261020-vcr) | **Tasks:** 60 | **Commits:** 177 first-parent (no upstream sync) | **Timeline:** 5 days (2026-10-16 → 2026-10-20)

### What Was Built

- **Dependabot integration came first.** Lombok 1.18.48, Spotless 8.10.4 and slf4j-reload4j 2.0.20 were merged into the working branch (`82524e12`) before any code work. The one anchor drift is forgiven by a full-SHA, path- and pattern-pinned exemption row, not by a script edit. The pin guard closes the 17-REVIEW gaps. The user disabled the inherited-red nightly, confirmed the Dependabot entry and revoked the read-only token.
- **Backlog 999.3 is closed.** A writer value-conversion failure is a metadata-only `DataException` with a `WithheldMessageException` cause. The 184-case classification matrix landed green on the unchanged writer first and stayed byte-identical after the fix. The writer tests are off Mockito inline mocking.
- **`DeclaredNullability` is hardened.** It is total for a null root or a null type, `normalise` is quote-aware, and an unpaired element gets a WARN, which exposed backlog 999.4. Every 17-REVIEW and 19-REVIEW finding was dispositioned with an ancestor-checked commit pointer.
- **`v1.7.0_gg3` was published (`3376a18f`) with a measured rollout note.** The real gg2 and gg3 class trees were run over 44 fixture tables, the rollback retry was measured, and the Jackson residual is pinned by a live test. The suite ran 1281 tests twice.
- **Quick 261020-vcr fixed the published note.** It closed the 14 findings of review rounds 3–5, including a false "safe to roll back" for connectors with three or more topics or with `enableDbTopicSplit=true`. The note was republished as `6a2a87a5`, and no tag moved.

### What Worked

- **The pin went in before the change.** WRT-14's 184 cases were green on the unchanged writer and stayed byte-identical after WRT-13. That makes "retry classification unchanged" a measured fact, not a review opinion.
- **The release was measured before the note was written.** Running both releases' table-description code over 44 fixtures found the one shape that encodes differently, so the rollback clean stop is scoped to it and nothing else.
- **The Dependabot merge went first, with a pinned gate exemption.** The anchors gate ran unchanged over the whole milestone, and twelve fail-first self-tests prove the exemption forgives nothing broader.
- **Independent review ran until a round came back clean.** The four rounds found 7, 5, 2 and then 0 findings. Each round used new IDs, and a disposition gate checked that every row's commit touched exactly its finding's files.
- **Subagent claims were checked against the source.** The integration checker's "blocker" was a misread of a section heading. The reviewer's WR-10 fix text would itself have missed a key. Reading the code caught both.
- **Direct-approval gates held.** The rehearsal `push` and both `publish` answers came from the user directly.

### What Was Inefficient

- **The pre-gate review was inline again.** Plan 24-05 reviewed the note inside an executor and closed at `open: 0`. The orchestrator-spawned reviewer after publication found five warnings, which forced a post-publication republish. This is the Phase 15 lesson recurring despite a memory note.
- **The close started before the audit.** "Ready to audit" was the last commit, but the audit had not run. The pre-flight gate caught it, and the close detoured through the audit, a quick task and a re-audit.
- **Verification staleness, for the fifth time.** All four phases read stale at close, Phase 24 included, because the quick task edited its documents.
- **The cheaper-model integration checker produced two false gaps,** which cost a verification pass. The executor's scratch findings gate had a case bug that the plan carried.

### Patterns Established

- **Operator docs get an orchestrator-spawned, fresh-context `gsd-code-reviewer`, repeated until a round finds nothing.** Each round appends `### WR-NN`/`### IN-NN` headings with never-reused IDs, followed by a disposition gate with counts.
- **A code-derived statement in an operator doc is labelled** "read from the connector code, not measured" when no measurement backs it.
- **A corrected published note carries a revision notice** that links exactly the items that differ from the tagged copy. A gate computes that set.
- **A post-publication docs fix runs as a quick task with release gates:**
  - the rollback demo on a dry-run merge and on the real merge;
  - checks on the merge commit before the push;
  - exactly one CI run;
  - origin tags byte-equal before and after.

### Key Lessons

1. **The independent docs review belongs before the gate.** An executor cannot spawn a reviewer, so the orchestrator must do it before the rehearsal or push gate.
2. **A reviewer's Fix text is a proposal.** WR-10's suggestion, which copied the gg1 note's rule, would have reintroduced a false "safe". Check every key, query or command claim against the code.
3. **Verify a subagent's "blocker" against the files before acting on it.** Both integration "gaps" were misreads.
4. **The quantifiers in operator docs must match the measurement:** "the four inserts that were run", "one table". Rounds 3–5 were mostly this one defect class.

### Quality Observations

- **Code review** ran on all four phases, with 0 critical findings. 24-REVIEW ended at 19 findings (11 warnings, 8 info), and all of them are fixed or dispositioned. The 21-, 22- and 23-REVIEW advisories are deferred with re-open triggers in `24-MILESTONE-CLOSE-RECORD.md`.
- **Security audits** verified all four phases with `threats_open: 0`.
- **The final suite** ran 1281 tests with 0 failures, 0 errors and 18 named skips on `latest` 26.9.19.9, twice. `testUnit` ran 838 tests with Docker stopped. CI was green on `3376a18f` (39472696952) and on `6a2a87a5` (39496482074).
- **`src/main` changed by +227/−26 lines in 4 files,** with one new file, `WithheldMessageException`.

### Cost Observations

- **Model mix for the quick task:** an opus planner, a sonnet executor and reviewers, and a haiku integration checker.
- **Notable:** the haiku checker's two false gaps cost a verification pass, while every sonnet review round found real issues.

---

## Milestone: v1.7.0_gg4-hardening — Dependency Absorption, Discovery Defects & Review Debt

**Shipped:** 2026-10-23 (closed 2026-10-24)
**Phases:** 5 | **Plans:** 32 | **Tasks:** 81 | **Commits:** 298 (266 first-parent) | **Timeline:** 3 days (2026-10-21 → 2026-10-24)

### What Was Built

- **Dependency absorption came first.** Nine Dependabot merges (M1 `50f56289`) and upstream's untagged tail (M2 `38265d26`) were taken as two mechanical merges behind the unedited anchors gate. Exemption rows were generated from the gate's own output, and the pin guard's reader was fixed before the first authored build edit.
- **The Confluent archive was repaired and guarded.** Shadow 9 produced a green build with 25 nested jars. `verifyConfluentArchive` now fails the build on that shape, and 176 Kafka references were proven present in the production worker's jars, so `connect-api` 4.4.0 is compile-time only.
- **Backlog 999.4 is closed.** A declared Tuple element named `size`, `size0` or `size<digits>` is kept. A committed DESCRIBE spike (47 fixtures) and the measured affected set (25 tables) came before any `src/main` change, and the V1/V2 describe loop became one `DescribeTableBuilder`.
- **Backlog 999.5 is closed.** Names and Enum labels are matched under the raw `CREATE TABLE` identifier on both clients, after a twelve-character live spike and pins that landed before the decode change.
- **The writer failure path and the carried test debt are cleared.** A Jackson failure no longer names a Map key, an unknown Enum label names the column, and the coverage list holds all 21 fork classes.
- **`v1.7.0_gg4` was published (`21c51598`)** with a rollout note whose commands each equal an evidence block, and the suite ran 1,865 tests twice on `latest`.

### What Worked

- **Spike, then pin, then fix.** Phases 26 and 28 each measured the server's real rows and committed them as fixtures before touching `src/main`, so the behaviour change was a measured set (25 of 47 tables, 16 of 24 name tables) rather than an argument.
- **Behaviour-preserving extraction was proven, not asserted.** The `DescribeTableBuilder` extraction matched all 47 pre-extraction snapshots on its first run.
- **Release-phase scope held.** Phase 29 edited no code; 16 review findings were deferred with a reason, an owner and a trigger instead of being fixed under release pressure.
- **Measuring the previous release found a real hazard.** The rollback tree builds a green archive with 25 nested jars, and the note says to redeploy the gg3 archive instead.

### What Was Inefficient

- **The review budget was overrun.** The roadmap allowed three review rounds on the rollout note; it took four, and round four found IN-09. The deviation needed the user's acceptance at UAT, and the IN-09 fix was never re-reviewed.
- **Verification staleness again.** Phases 25–28 read stale at close, so the close was an override. Phase 26's staleness has no explained cause: no covered file was edited after its verification date.
- **Host memory pressure crashed the OpenJ9 test JVM** five times on 2026-10-21/22 at the known `Mockito.spy` frame. The Phase 26 gate ran on HotSpot 21 (`-PjavaVersion=21`) as a result.
- **The audit's requirement count was off by one** (37 stated, 36 in `REQUIREMENTS.md` and its traceability table).

### Patterns Established

- **A fork-owned builder takes raw server lines, and the raw `CREATE TABLE` identifier is the canonical key** for names and Enum labels.
- **A size-named Tuple row is kept only when its parsed parent declares the key;** an unreadable parent fails closed to the old behaviour plus one metadata-only WARN.
- **A release phase makes no code edit.** Findings it cannot fix go into a milestone close record that `/gsd-complete-milestone` reads.
- **Archive identity against the previous release is pinned by a per-release allow-list,** compared manually at release time.

### Key Lessons

1. **A green build is not a usable artifact.** Shadow 9 passed the build with an unusable archive. Add a check on the shipped artifact itself, not only on the build.
2. **Budget review rounds from the roadmap, and record the overrun as it happens.** A fourth round needed an after-the-fact acceptance.
3. **Count requirements from the traceability table, not from prose.** The audit text said 37 and the table holds 36.
4. **Check why a verification reads stale before calling it drift.** For Phase 26 the usual explanation (later edits to covered files) does not hold, and the cause is still unknown.

### Quality Observations

- **Code review** ran on all five phases. The 16 findings left unfixed are carried in `29-MILESTONE-CLOSE-RECORD.md` with owners and re-open triggers.
- **Security audits:** `29-SECURITY.md` records the Phase 29 verification.
- **The final suite** ran 1,865 tests twice with 0 failures and 18 named skips on `latest` 26.9.19.9 × V2. `testUnit` ran 1,278 tests with Docker stopped. CI was green on `21c51598` (40017036598).
- **`src/main` changed in 12 files (+792/−256),** including upstream's tail. The new classes are `DescribeTableBuilder` and `ParentShape`.

### Cost Observations

- Model mix and session counts were not recorded for this milestone.

---

## Milestone: v1.7.0_gg5-ci — CI & Release Workflow Modernization

**Shipped:** 2026-10-27 (closed 2026-10-28)
**Phases:** 3 | **Plans:** 16 | **Tasks:** 26 | **Commits:** 133 | **Timeline:** 4 days (2026-10-24 → 2026-10-28)

### What Was Built

- **The release path is pinned and modern.** `release.yaml`, `pre-release.yaml` and `increment-version.yml` run only SHA-pinned actions. Both release files build with the Gradle wrapper through `setup-gradle`, so `verifyConfluentArchive` runs on the release path, and publish with `gh release create`.
- **A pin guard came first.** CIG-01 was seen red on the unchanged files before they were pinned, and the nightly was then written under it.
- **A ref-derived dry run** builds and attaches the archive to a throwaway draft and creates no release and no tag.
- **The integration harness was repaired.** A Java 17 connector jar against a Java 11 Connect worker failed 54 of 54 tests; moving the worker to `cp-server-connect:7.9.6` made all 54 pass, with no skip list.
- **A fork-owned nightly** runs `integrationTest` on `latest` × V2 in the runner's Docker, variable-gated and read-only, while upstream's `integrationTests.yaml` stays byte-identical and disabled under a SHA-256 guard.
- **`v1.7.0_gg5` was published (`3a3a15a9`)** with no connector code change, a rollout note whose rollback ran as written, and the nightly's first manual run green before the operator enabled it.

### What Worked

- **Seen-red guards.** The pin guard, the NIT-02 byte guard and the workflow guard were each shown failing on the real or a one-byte-edited file before they were trusted.
- **Measure before deciding.** A full local `integrationTest` run came before any nightly design, and it found the single root cause (Java 11 worker) behind 54 failures.
- **The release phase kept its scope.** `git diff v1.7.0_gg4 v1.7.0_gg5 -- src/main` is empty, and the publication gates (two equal suite runs, one green CI run before the tags) held.
- **Orchestrator-inline approval gates.** Dispatches and variable changes were the operator's own acts, recorded in the evidence file.

### What Was Inefficient

- **NIT-03 had to move from Phase 31 to Phase 32** (D-02): GitHub dispatches a workflow only from the default branch, so the nightly could not run before publication. The roadmap assumed otherwise.
- **The review budget capped again.** The rollout note hit the three-round cap with two Info findings fixed and not re-reviewed.
- **Phase 30 and 31 review advisories stay open**, including about 180 duplicated lines between the two release workflows.
- **Bookkeeping drift.** 32-04..07 SUMMARY `requirements-completed` are empty, and 31-02's frontmatter still claims NIT-03 after it moved.
- **The real publish path was never exercised.** An accidental `release.yaml` dispatch was cancelled mid-build.

### Patterns Established

- **A workflow guard enumerates `.github/workflows` and exempts upstream files by name,** so a new fork workflow is covered without editing the guard.
- **A byte-pinned upstream file** is guarded by SHA-256 plus length, and its disabled state is re-read from the Actions API after publication.
- **A schedule is enabled by a repository variable** only after the first green manual run.

### Key Lessons

1. **Check how the platform dispatches before planning a verification step.** The default-branch rule for `workflow_dispatch` moved a requirement across phases.
2. **A red suite with one cause is cheaper to fix than to skip.** Fixing the worker image beat building a 54-entry skip list.
3. **Dry runs do not prove the real publish.** Plan for one real publish to be the first live test, or exercise it on a scratch repository.
4. **Fix `requirements-completed` frontmatter in the same plan that moves a requirement,** so the audit's three-source check does not rest on VERIFICATION prose.

### Quality Observations

- **Code review** ran on all three phases; the 6 warnings and 7 Info findings left open in Phases 30 and 31 are listed in `MILESTONES.md`.
- **Security audits:** Phase 31 `SECURED 36/36`, Phase 32 `SECURED 38/38`.
- **The final suite** ran 1,961 tests twice with 0 failures and 18 named skips on `latest` 26.10.3.7 × V2. `testUnit` ran 1,374 tests with Docker stopped. CI was green on `3a3a15a9` (40416215635).
- **`src/main` did not change.**

### Cost Observations

- Model mix and session counts were not recorded for this milestone.

---

## Milestone: v1.7.0_gg6-maintenance — Maintenance: Dependency, Upstream Tail, Client 0.11.0 & Release

**Shipped:** 2026-11-01 (closed the same day)
**Phases:** 6 | **Plans:** 23 | **Tasks:** 57 | **Commits:** 319 | **Timeline:** 4 days (2026-10-28 → 2026-11-01)

### What Was Built

- **The dependency sweep went in one gated merge per update** (lz4-java 1.12.1, okhttp, Gradle 9.8.2, setup-java), and protobuf-java 4 was declined by an exact-name Dependabot ignore with the measured `VerifyError` recorded.
- **Upstream's untagged tail** merged as one mechanical commit; `additionalRetriableErrorCodes` is pinned end to end.
- **A buffered connector under a RegexRouter-style SMT commits the offsets Connect assigned** (three one-line sites), pinned red-first.
- **Client 0.11.0 shipped** behind one revertable commit after pins on 0.9.6; the RowBinary golden held byte for byte.
- **CI hardening:** `bump_version.py`, the archive compare in both release workflows, a 36-row advisory ledger.
- **`v1.7.0_gg6` was published (`72e8ccff`)** with the tag and the release created by the publish run under the workflow token, after a green dry run from a scratch branch.

### What Worked

- **Pins before the bump.** The 0.9.6 behaviour was pinned and a bare 0.11.0 worktree turned exactly the expected pins red before any code changed.
- **Dry run on the runner before the publish.** The first run of the compare chain on a runner was the dry run, and it was green, so the publish run only had the tag and release steps to prove.
- **Gates kept their shape under a long review.** Twelve review rounds still ended with 42 of 43 findings fixed and the documents frozen before the allow-list was generated last.
- **Read-back after every user-visible step** (release, tag, asset digest, PR states) found no surprise.

### What Was Inefficient

- **The review loop ran 12 rounds against a plan cap of 3**, each extension a user decision, and the last two Info fixes were never re-read.
- **Both full suites needed JDK 21** after the default OpenJ9 JDK 17 crashed twice in Mockito, plus ~8 GB core dumps to clean up.
- **A date gate fired at publication:** the CHANGELOG heading carried the planning date, and the merge landed a day later.
- **Plan scope vs approval scope drifted:** the plan said the user runs the publication, the user later asked the orchestrator to run it; evidence entries had to say so.
- **Evidence said "not read" where one read-only call would have answered** (who closed #10 and #17).

### Patterns Established

- **A user-run handoff file per irreversible step** (U1–U5) with preconditions, expected output and failure rules, and an orchestrator runbook that re-checks origin before each step.
- **Push by SHA to an explicit ref, never by branch name,** and a merge commit built detached on the published tip so the local branch is never moved.
- **The tag is created by the publish run, and the tag-absent gate refuses a hand-pushed tag.**

### Key Lessons

1. **Put the date into the release gate, not the document.** Either write the CHANGELOG date at merge time or make the heading date a checked precondition one step earlier.
2. **Decide who runs the publication when planning, and write it into the handoff.** Switching executor late costs a deviation record in every entry.
3. **Cap the review loop by findings severity, not by rounds.** Late rounds found Info-level wording; a severity threshold would have closed it earlier.
4. **A dry run on the runner is worth doing even when local gates pass.** It is the only proof of the compare chain's CI wiring.

### Quality Observations

- **Code review** ran per phase; the release documents had the 12-round independent review. **Security audits:** Phase 38 `SECURED 16/16`.
- **The final suite** ran 2,270 tests twice with 0 failures and 18 named skips on `latest` 26.10.3.7 × V2 (JDK 21); `testUnit` ran 1,672 with Docker unreachable.
- **7 files changed in `src/main`** since `v1.7.0_gg5`.

### Cost Observations

- Model mix and session counts were not recorded for this milestone.

---

## Milestone: v1.7.0_gg7-followup — Follow-up Debt, Dependency Sweep & Document Cleanup

**Shipped:** 2026-11-03 (closed 2026-11-04)
**Phases:** 6 | **Plans:** 22 | **Tasks:** 59 | **Commits:** 284 since `v1.7.0_gg6` | **Timeline:** 3 days (2026-11-01 → 2026-11-03)

### What Was Built

- **gson 2.15.0 and `setup-gradle` 6.4.1** went in as their own gated merges, the latter pinned by commit in all four fork workflows.
- **The writer and the Keeper provider close the helper clients they create** (F-1), pinned on a Mockito-free counting seam seen red first.
- **A stalled client V2 `async=false` insert ends after `clickhouseClientInsertTimeoutMs`** (F-2) as a retriable timeout; the progress-header escape was measured against a real server and recorded.
- **Three isolated `src/main` edits** (`originalTopic()`, the `RetriableException` cause-chain pass-through, the FUT-05 start-up WARN), each its own revert unit.
- **Phase 37 leftovers and the published notes** were fixed or owned in an 18-row ledger.
- **`v1.7.0_gg7` was published (`94834763`)** after a five-round reviewed note, two equal green suites and a green dry run.

### What Worked

- **Red-first pins on a counting seam and a latch-held stall server** made F-1 and F-2 provable without Docker.
- **Measuring the claim at the end.** The T6 progress-header claim was re-opened and measured against a real server rather than shipped as "derived"; the note and CHANGELOG now say what happened.
- **The runbook's per-step origin re-check** (custom_build, tags, run counts) caught nothing wrong because it ran before every push and dispatch.
- **Read-back after every origin write** (release, tag, asset digest, PR states).

### What Was Inefficient

- **The T6 re-open after the approval gate** voided the bundle: a fresh review round, the gates and the rehearsal re-ran (about 2.5 hours). The claim should have been measured before the documents froze.
- **Five review rounds against a plan cap of 3**, and the fixes after rounds 4 and 5 were never read by a fresh reviewer.
- **Evidence time stamps were written from memory, not a clock;** the verifier found several earlier than GitHub's own times.
- **A date gate fired again:** the CHANGELOG heading date lagged the merge by a day, as at gg6, and was kept as a deviation.
- **Who runs the publication was ambiguous again:** the plans said the user, and the orchestrator ran U1 to U5 on the user's words, with U4 as an explicit override.

### Patterns Established

- **A claim-bearing row carries its measurement label in the note and a checker that fails the build when the label and the evidence disagree** (`44-note-check.py`).
- **The evidence note is the place to correct an evidence mistake,** not an edit of the entry.

### Key Lessons

1. **Measure every claim the note labels "derived" before the documents freeze,** when one probe can settle it.
2. **Put the date and the executor of the publication into the plan,** so neither costs a deviation record.
3. **Take evidence times from a clock command,** never from the writer's estimate.

---

## Milestone: v1.7.0_gg8-closeout — Gap Closure, Upstream Tail & Release

**Shipped:** 2026-11-06 (closed the same day)
**Phases:** 5 | **Plans:** 25 | **Tasks:** 50 | **Commits:** 302 since `v1.7.0_gg7` (`94834763`) | **Timeline:** 3 days (2026-11-04 → 2026-11-06)

### What Was Built

- **Upstream's tail `83808df9`** landed as one mechanical merge behind the rollback tag `pre-v1.7.0_gg8`; #857's record-context serialization failures were kept value-free on the RowBinary and the JSON routes, and the slash-column and `fromJsonRow` changes were reconciled with the fork's raw-identifier matching.
- **Bounded insert phases:** a client V2 body-write stall ends at `clickhouseClientInsertTimeoutMs` as a retriable error, the client V1 insert sites wait through a bounded `awaitInsertResponseV1`, and the limits that remain were measured against a real server and recorded.
- **`ClickHouseSinkTask.stop()`** reaches the proxy task's stop in a `finally`; the unbounded redelivery of a `RetriableException` from `put` is pinned (108 Docker-free cases) and recorded as a limit, and FUT-05 was closed with no validator.
- **The Phase 37 leftovers** each ended fixed or closed with a reason in a 57-row ledger (10 fixed, 47 closed), and the gg6 and gg1 notes lost their planning identifiers.
- **`v1.7.0_gg8` was published (`3f09b98d`)** after a 22-row note reviewed in five fresh-context rounds, a 17-row exact allow-list, two equal green suites of 2,928 tests and a green dry run; the publish run created the tag and the release, and the two `scratch/clt-07-*` branches were deleted from `origin`.

### What Worked

- **Docker-free pins seen red against upstream's own code.** The value-free repair of #857 was pinned by cases that fail on upstream's wrapper, so the fork's policy could not be merged away silently.
- **A mechanical merge first, repairs after.** The tail landed as one commit with a per-path checklist and an unedited tail gate; the two upstream tests it broke needed two minimal test edits.
- **One ledger with a checking script.** Every row carries a fix commit or a written reason and a re-open trigger, and `48-ledger-check.py` resolves all 14 commit pointers, so "owner: user" rows stopped carrying over.
- **A superseding entry instead of an edit.** The failed first allow-list measurement (E-14) stayed committed and a later entry (E-15) corrected it.
- **Re-measuring a limit on a real server** (Phase 46) rather than shipping it as derived, as in gg7.
- **One user word per origin step, with read-back,** kept the irreversible tail auditable (E-21, E-23 to E-30).

### What Was Inefficient

- **The allow-list row count was assumed, not measured:** the plan said 12 exact rows, the final tree needed 14 and then 17, and the plan's expected count and the roadmap wording had to be corrected.
- **Plan checks asked the user for decisions the plan could have defaulted.** Phase 48's plan check came back with U-12 (how to read criterion 3), which only confirmed what default D-1 already did, and Phase 45 went through three plan-check iterations that each ended in a user answer widening the scope.
- **The document review needed five rounds against a cap of three.** Rounds found 15, 6, 5, 4 and 2 findings (32 in all), because each round of fixes introduced a new overclaim; the reviewers' proposed fix text was wrong or too strong in eleven cases and executors had to correct it. The last two fixes (WR-20, WR-21) were never read by a fresh reviewer.
- **The user was asked at the review-round cap three times** (two extensions and a declined sixth round), each a decision the plan had not scheduled.
- **A frozen evidence helper rejected a recorded `fail`,** so the corrected measurement needed a superseding entry (E-15 over E-14) rather than a fix of the first one.
- **The hygiene scan flags one ordinary English word (the verb in "to hold up")**, so documents had to be reworded around it.
- **Two overlapping Gradle/Testcontainers jobs broke the first full suite of Phase 48 plan 03:** the suite ran beside the tail gate and ended with eight `initializationError` testcases (`Could not connect to Ryuk`); it passed when re-run alone.
- **The configured haiku integration checker was too shallow** and was replaced by a sonnet checker for the audit; its read-only checks found the one real miss.
- **Published wording about the publication went stale at the moment of publication again:** FORK-DELTA lines 5 and 318 still call `v1.7.0_gg8` unpublished in the published tree (INT-9), the same class as the gg6 future-tense lines.

### Patterns Established

- **A recorded failing measurement is superseded, never edited:** the new entry names the one it replaces (`supersedes_entry`), and the plan counts are corrected from it.
- **Allow-lists are exact rows with a rule enforced by a unit test over every shipped list** (a wildcard row needs two literal path segments), and the list is generated last from the final tree.
- **The release tag is made an ancestor of the release branch by a tree-neutral merge** of the published tip, so the archive compare resolves its baseline from the previous tag.
- **The disposition ledger with a checking script** is the place a carried review row ends, as a fix or a closed reason with a trigger.

### Key Lessons

1. **Never write a count that comes from a generated artifact into a plan as a fact.** Write "to be measured on the final tree" and let the generated list set the number (12 became 14, then 17).
2. **Treat a reviewer's fix text as a hypothesis and a fix round as a new change to review.** Check each proposed text against the code before applying it (eleven of 32 needed correction), and write the narrowest statement that is true; expect the next round to find what the fixes added.
3. **Put the default into the plan when the answer follows from a rule already in it,** and ask the user only for choices that change scope or risk.
4. **Run one Testcontainers-using Gradle job at a time.** A gate and a suite that overlap fail on Ryuk, and the failure reads as a test problem.
5. **Word documents about the publication state so they stay true after the merge,** or flip them in the merge commit; the state "not yet published" is false the moment the release exists.
6. **Pick the integration checker's model for the depth of the checks,** and verify every gap it reports against the files.

### Cost Observations

- Model mix: not measured. The only model fact in the record is that the integration checker ran on sonnet in place of the configured haiku; no per-model token counts are kept in this repository.
- Sessions: not measured.
- Notable: the gated full suite grew from 2,675 tests at the Phase 45 gate to 2,928 at the release (2,689, 2,784, 2,898 and 2,923 at the baselines in between), and each gated phase ran its own full suite on ClickHouse `latest` 26.10.3.7 × client V2.

## Cross-Milestone Trends

### Process Evolution

| Milestone | Phases | Plans | Key Change |
|-----------|--------|-------|------------|
| v1.2.9_gg4-tests | 5 | 16 | First GSD milestone on this repo. Established parallel independent test tracks, blocking-human checkpoints for out-of-scope production changes, and real test/build commands in `config.json`. |
| v1.6.0_gg1-sync | 6 | 24 | First upstream sync. Mechanical-merge-then-intent with a byte-identity invariant, a generated per-path merge checklist, scratch-branch CI rehearsal, and human-gated one-way publication. |
| v1.7.0_gg1-sync | 4 | 25 | Second sync, 4 days against 20, because the recipe was reused with a parameterised invariant script. Hardening went on top of the merged tree. Behaviour ledger, twin-table parity tests and seen-red mutation checks; one commit per dependency bump. |
| v1.7.0_gg2-hardening | 5 | 29 | First milestone without a sync. Docs-only early publication with release docs reviewed before the gate, a spike-first go/no-go that could not hold the release, operator claims pinned by live tests, and the first close with a passed milestone audit. |
| v1.7.0_gg3-hardening | 4 | 23 | Second milestone without a sync. The classification pin landed before the fix, the gg2/gg3 encoding diff was measured before the rollout note, and the Dependabot merge went first with a pinned gate exemption. A post-publication docs fix ran independent review rounds until one came back clean. |
| v1.7.0_gg4-hardening | 5 | 32 | Third milestone without a full sync (a tagless mini-sync only). Spike-then-pin-then-fix for both discovery defects, a build-failing check on the shipped archive, and a release phase that edits no code and carries unfixed findings in a close record. |
| v1.7.0_gg5-ci | 3 | 16 | First CI-only milestone, with no connector code change. Guards seen red before the files they protect, a measured full integration run before the nightly design, and a manual-dispatch gate that had to move to the release phase. |
| v1.7.0_gg6-maintenance | 6 | 23 | Dependency sweep, tail merge, one fork-only offset fix and the client 0.11.0 jump in one milestone. Pins on the old client first, a revertable bump, a runner dry run before the publish, and a publish run that created the tag and release for the first time. |
| v1.7.0_gg7-followup | 6 | 22 | Follow-up debt in production code with red-first pins (a counting seam, a latch-held stall server), one isolated revert unit per `src/main` edit, a measured claim re-opened late, and a publication run on the user's words with a per-step origin re-check. |
| v1.7.0_gg8-closeout | 5 | 25 | Gap closure on top of an upstream tail merged mechanically and repaired value-free, bounded insert phases measured against a real server, a 57-row disposition ledger with a checking script, and a release whose document review ran five rounds against a cap of three. |

### Cumulative Quality

| Milestone | Tests | Critical Review Findings | Production Bugs Fixed | Tracked Follow-ups |
|-----------|-------|--------------------------|----------------------|--------------------|
| v1.2.9_gg4-tests | 187 → 371 | 0 | 7 (+1 pinned by decision) | 9 |
| v1.6.0_gg1-sync | 371 → 663 (incl. upstream's) | 4 (all fixed) | 2 silent merge reversions + D-17 + CR-01 auto.evolve (R-01 still pinned) | 17 |
| v1.7.0_gg1-sync | 663 → 830 | 0 | R-01 data loss, Debezium Timestamp, nested-null desync, #820 shadowing, DESCRIBE depth, Int256, 3 config/metadata | 11 (all 17 carried closed) |
| v1.7.0_gg2-hardening | 830 → 988 | 1 (CR-01, fixed) | 999.1 Nullable Enum/Tuple mis-storage, empty-CDC rows on 3 routes, message-less NPE, nameless missing-value error, raw DateTime in logs | 10 (all 11 carried closed) |
| v1.7.0_gg3-hardening | 988 → 1281 | 0 | 999.3 record values in writer errors, `DeclaredNullability` null/escape/unpaired cases, pin-guard false failures, four operator-doc rollback hazards (step order, `exactlyOnce=false`, 3+ topics, `enableDbTopicSplit` keys) | 11 (all 10 carried closed) |
| v1.7.0_gg4-hardening | 1281 → 1865 | 0 | 999.4 size-named Tuple element dropped at discovery, 999.5 doubled backslash in names and Enum labels, Jackson Map key in the JSON-as-string failure text, Enum-label NPE, Shadow 9 nested-jar archive | 16 unfixed review findings carried (all gg3 carried items closed) |
| v1.7.0_gg5-ci | 1865 → 1961 | 0 | Integration harness Java 11 worker (54 of 54 connector tests failing), `pre-release.yaml` Gradle `7.4.2`, archived release actions; no connector code change | 13 review advisories open in Phases 30 and 31 (6 WR, 7 IN) |
| v1.7.0_gg6-maintenance | 1961 → 2270 | 0 | Buffered offsets under topic-renaming SMTs committed for the wrong partitions, `vnull` version bump, the first-start reread documented in the rollout note, 7 files in `src/main` | 11 open follow-ups carried |
| v1.7.0_gg7-followup | 1672 → 1826 (testUnit); 2270 → 2425 (full suite) | 0 | F-1 helper clients never closed, F-2 no insert timeout with `async=false`, OI-35-1 offsets under the original topic, wrapped `RetriableException` classification, F-3 cross-connector Datagen count | 6 carried (see the audit) |
| v1.7.0_gg8-closeout | 1826 → 2325 (testUnit); 2425 → 2928 (full suite) | 0 | `ClickHouseSinkTask.stop()` skipped the proxy task's stop when the strategy threw, a client V2 body-write stall and client V1 insert waits unbounded, upstream #857's record-bearing serialization errors made value-free, the unused public `ESCAPED_NEWLINE` removed from the jar | 6 open items carried (see the audit) |

### Top Lessons (Verified Across Milestones)

1. **Verification goes stale in sequential phases.** Nine of ten milestones closed as `override_closeout` because later phases edited files that earlier verifications covered. That held even when the milestone audit passed. Re-verify at close, or plan for the override.
2. **Blocking-human checkpoints on irreversible or production-affecting calls pay off.** They fired at least twice in every milestone and were right each time. Examples: R-01 pinned rather than fixed, KEEP over DROP, and every one-way publication.
3. **Check the environment and the gate before trusting a result.** In v1.2.9_gg4-tests a red baseline turned out to be an environment artifact (`TESTCONTAINERS_HOST_OVERRIDE`). In v1.6.0_gg1-sync a green run turned out to be against the wrong server (`CLICKHOUSE_VERSION_DEFAULT`).
4. **Reuse compounds.** Each milestone's tools made the next one cheaper: the suite (v1.2.9) gated the first sync, and the first sync's invariant script and checklist made the second take 4 days. Keep those tools current at every close.
5. **Operator-facing claims need live evidence.** In v1.7.0_gg1-sync review caught a destructive `TRUNCATE` instruction, and in v1.7.0_gg2-hardening a live test overturned the gg1 note's deduplication claim. Review rollout docs before the publish gate, and back every behavioural claim with a test. In v1.7.0_gg3-hardening an executor's inline pre-gate review missed five warnings that an independent reviewer found after publication, so the independent review must be orchestrator-spawned and must come before the gate.
6. **Independent review of release documents does not converge inside its planned cap.** The gg6 note took twelve rounds, the gg7 and gg8 notes five each against a cap of three, and in gg8 the reviewers' own fix text was wrong or too strong in eleven of 32 findings. Plan the cap as a decision with a severity rule, and have every proposed text checked against the code.

# Roadmap: ClickHouse Kafka Connect — `custom_build` Fork Test Coverage

## Milestones

- ✅ **v1.2.9_gg4-tests Fork Test Coverage** — Phases 1-5 (shipped 2026-09-18)
- ✅ **v1.6.0_gg1-sync Upstream v1.6.0 Sync** — Phases 6-11 (shipped 2026-10-07)
- ✅ **v1.7.0_gg1-sync Upstream v1.7.0 Sync & Follow-up Hardening** — Phases 12-15 (shipped 2026-10-10)
- ✅ **v1.7.0_gg2-hardening Follow-up Hardening & CI Hygiene** — Phases 16-20 (shipped 2026-10-14)
- ✅ **v1.7.0_gg3-hardening Record-Data Exposure & Review Debt** — Phases 21-24 (shipped 2026-10-20)
- ✅ **v1.7.0_gg4-hardening Dependency Absorption, Discovery Defects & Review Debt** — Phases 25-29 (shipped 2026-10-23)
- ✅ **v1.7.0_gg5-ci CI & Release Workflow Modernization** — Phases 30-32 (shipped 2026-10-27)
- ✅ **v1.7.0_gg6-maintenance Maintenance: Dependency, Upstream Tail, Client 0.11.0 & Release** — Phases 33-38 (shipped 2026-11-01)
- ✅ **v1.7.0_gg7-followup Follow-up Debt, Dependency Sweep & Document Cleanup** — Phases 39-44 (shipped 2026-11-03)
- ✅ **v1.7.0_gg8 Gap Closure, Upstream Tail & Release** — Phases 45-49 (shipped 2026-11-06)
- 🚧 **v1.7.0_gg9 #870 Fix Release** — Phases 50-51 (in progress)

## Phases

<details>
<summary>✅ v1.2.9_gg4-tests Fork Test Coverage (Phases 1-5) — SHIPPED 2026-09-18</summary>

- [x] Phase 1: Test Infrastructure & Green Baseline (3/3 plans) — completed 2026-09-16
- [x] Phase 2: Fork SMT Coverage (5/5 plans) — completed 2026-09-16
- [x] Phase 3: Table Metadata & JSON/Dynamic Types (3/3 plans) — completed 2026-09-17
- [x] Phase 4: JSON Insert Path & Connector Plumbing (3/3 plans) — completed 2026-09-18
- [x] Phase 5: CI & Final Verification (2/2 plans) — completed 2026-09-18

Full phase details: [`milestones/v1.2.9_gg4-tests-ROADMAP.md`](milestones/v1.2.9_gg4-tests-ROADMAP.md)
Requirements as shipped: [`milestones/v1.2.9_gg4-tests-REQUIREMENTS.md`](milestones/v1.2.9_gg4-tests-REQUIREMENTS.md)
Phase artifacts: `milestones/v1.2.9_gg4-tests-phases/`

</details>

<details>
<summary>✅ v1.6.0_gg1-sync Upstream v1.6.0 Sync (Phases 6-11) — SHIPPED 2026-10-07</summary>

- [x] Phase 6: Merge Groundwork & Build Migration (3/3 plans) — completed 2026-09-18
- [x] Phase 7: Type Mapping, Writer, Helper Client & Config (4/4 plans) — completed 2026-09-19
- [x] Phase 8: Orchestration & JMX Re-plumbing (3/3 plans) — completed 2026-09-19
- [x] Phase 9: Metadata-free JSON Path — Keep or Drop (3/3 plans) — completed 2026-09-20
- [x] Phase 10: Test Harness Reconciliation (3/3 plans) — completed 2026-09-20
- [x] Phase 11: Full Suite, CI & Publication (8/8 plans) — completed 2026-10-07

Full phase details: [`milestones/v1.6.0_gg1-sync-ROADMAP.md`](milestones/v1.6.0_gg1-sync-ROADMAP.md)
Requirements as shipped: [`milestones/v1.6.0_gg1-sync-REQUIREMENTS.md`](milestones/v1.6.0_gg1-sync-REQUIREMENTS.md)
Phase artifacts: `milestones/v1.6.0_gg1-sync-phases/`

</details>

<details>
<summary>✅ v1.7.0_gg1-sync Upstream v1.7.0 Sync & Follow-up Hardening (Phases 12-15) — SHIPPED 2026-10-10</summary>

- [x] Phase 12: Upstream v1.7.0 Merge & Reconcile (5/5 plans) — completed 2026-10-08
- [x] Phase 13: Fork Hardening on the Merged Tree (8/8 plans) — completed 2026-10-08
- [x] Phase 14: Dependency Bumps & CI (4/4 plans) — completed 2026-10-10
- [x] Phase 15: Suite Gate, Publication & Rollout (8/8 plans) — completed 2026-10-10

Full phase details: [`milestones/v1.7.0_gg1-sync-ROADMAP.md`](milestones/v1.7.0_gg1-sync-ROADMAP.md)
Requirements as shipped: [`milestones/v1.7.0_gg1-sync-REQUIREMENTS.md`](milestones/v1.7.0_gg1-sync-REQUIREMENTS.md)
Phase artifacts: `milestones/v1.7.0_gg1-sync-phases/`

</details>

<details>
<summary>✅ v1.7.0_gg2-hardening Follow-up Hardening & CI Hygiene (Phases 16-20) — SHIPPED 2026-10-14</summary>

- [x] Phase 16: Early Docs Publication (3/3 plans) — completed 2026-10-11
- [x] Phase 17: CI, Build & Test Hygiene (4/4 plans) — completed 2026-10-12
- [x] Phase 18: Writer Correctness (4/4 plans) — completed 2026-10-12
- [x] Phase 19: Nullable Enum & Tuple Mapping (10/10 plans) — completed 2026-10-13
- [x] Phase 20: Release & Publication (8/8 plans) — completed 2026-10-14

Full phase details: [`milestones/v1.7.0_gg2-hardening-ROADMAP.md`](milestones/v1.7.0_gg2-hardening-ROADMAP.md)
Requirements as shipped: [`milestones/v1.7.0_gg2-hardening-REQUIREMENTS.md`](milestones/v1.7.0_gg2-hardening-REQUIREMENTS.md)
Milestone audit: [`milestones/v1.7.0_gg2-hardening-MILESTONE-AUDIT.md`](milestones/v1.7.0_gg2-hardening-MILESTONE-AUDIT.md)
Phase artifacts: `milestones/v1.7.0_gg2-hardening-phases/`

</details>

<details>
<summary>✅ v1.7.0_gg3-hardening Record-Data Exposure & Review Debt (Phases 21-24) — SHIPPED 2026-10-20</summary>

- [x] Phase 21: Dependabot Integration & CI Hygiene (5/5 plans) — completed 2026-10-19
- [x] Phase 22: Writer Record-Data Exposure (5/5 plans) — completed 2026-10-20
- [x] Phase 23: Declared-Nullability Hardening & Review Closure (6/6 plans) — completed 2026-10-20
- [x] Phase 24: Release & Publication (7/7 plans) — completed 2026-10-20
- [x] Quick 261020-vcr: rollout-note Round 3 fixes, review rounds 4-6, republished as `6a2a87a5` — completed 2026-10-20

Full phase details: [`milestones/v1.7.0_gg3-hardening-ROADMAP.md`](milestones/v1.7.0_gg3-hardening-ROADMAP.md)
Requirements as shipped: [`milestones/v1.7.0_gg3-hardening-REQUIREMENTS.md`](milestones/v1.7.0_gg3-hardening-REQUIREMENTS.md)
Milestone audit: [`milestones/v1.7.0_gg3-hardening-MILESTONE-AUDIT.md`](milestones/v1.7.0_gg3-hardening-MILESTONE-AUDIT.md)
Phase artifacts: `milestones/v1.7.0_gg3-hardening-phases/` · Quick tasks: `milestones/v1.7.0_gg3-hardening-quick/`

</details>

<details>
<summary>✅ v1.7.0_gg4-hardening Dependency Absorption, Discovery Defects & Review Debt (Phases 25-29) — SHIPPED 2026-10-23</summary>

- [x] Phase 25: Dependency Absorption & Upstream Mini-Sync (8/8 plans) — completed 2026-10-21
- [x] Phase 26: Size-Named Tuple Elements in Discovery (5/5 plans) — completed 2026-10-22
- [x] Phase 27: Writer Failure Path & Test Debt (5/5 plans) — completed 2026-10-23
- [x] Phase 28: Raw Identifier Names in Discovery (6/6 plans) — completed 2026-10-23
- [x] Phase 29: Release & Publication (8/8 plans) — completed 2026-10-24

Full phase details: [`milestones/v1.7.0_gg4-hardening-ROADMAP.md`](milestones/v1.7.0_gg4-hardening-ROADMAP.md)
Requirements as shipped: [`milestones/v1.7.0_gg4-hardening-REQUIREMENTS.md`](milestones/v1.7.0_gg4-hardening-REQUIREMENTS.md)
Milestone audit: [`milestones/v1.7.0_gg4-hardening-MILESTONE-AUDIT.md`](milestones/v1.7.0_gg4-hardening-MILESTONE-AUDIT.md)
Phase artifacts: `milestones/v1.7.0_gg4-hardening-phases/` · Research: `milestones/v1.7.0_gg4-hardening-research/`

</details>

<details>
<summary>✅ v1.7.0_gg5-ci CI & Release Workflow Modernization (Phases 30-32) — SHIPPED 2026-10-27</summary>

- [x] Phase 30: Release Workflows & Pin Guard (3/3 plans) — completed 2026-10-26
- [x] Phase 31: Fork-Owned Nightly Integration Tests (6/6 plans) — completed 2026-10-26
- [x] Phase 32: Release & Publication (7/7 plans) — completed 2026-10-27

Full phase details: [`milestones/v1.7.0_gg5-ci-ROADMAP.md`](milestones/v1.7.0_gg5-ci-ROADMAP.md)
Requirements as shipped: [`milestones/v1.7.0_gg5-ci-REQUIREMENTS.md`](milestones/v1.7.0_gg5-ci-REQUIREMENTS.md)
Milestone audit: [`milestones/v1.7.0_gg5-ci-MILESTONE-AUDIT.md`](milestones/v1.7.0_gg5-ci-MILESTONE-AUDIT.md)
Phase artifacts: `milestones/v1.7.0_gg5-ci-phases/`

</details>

<details>
<summary>✅ v1.7.0_gg6-maintenance Maintenance: Dependency, Upstream Tail, Client 0.11.0 & Release (Phases 33-38) — SHIPPED 2026-11-01</summary>

- [x] Phase 33: Dependency Sweep & Protobuf Decision (3/3 plans) — completed 2026-10-28
- [x] Phase 34: Upstream Tail Merge (3/3 plans) — completed 2026-10-29
- [x] Phase 35: Buffered Offset Commit Under Topic-Renaming SMTs (3/3 plans) — completed 2026-10-29
- [x] Phase 36: Client 0.11.0 Audit & Bump (4/4 plans) — completed 2026-10-31
- [x] Phase 37: CI Hardening & Advisory Debt (5/5 plans) — completed 2026-10-31
- [x] Phase 38: Release & Publication (5/5 plans) — completed 2026-11-01

Full phase details: [`milestones/v1.7.0_gg6-maintenance-ROADMAP.md`](milestones/v1.7.0_gg6-maintenance-ROADMAP.md)
Requirements as shipped: [`milestones/v1.7.0_gg6-maintenance-REQUIREMENTS.md`](milestones/v1.7.0_gg6-maintenance-REQUIREMENTS.md)
Milestone audit: [`milestones/v1.7.0_gg6-maintenance-MILESTONE-AUDIT.md`](milestones/v1.7.0_gg6-maintenance-MILESTONE-AUDIT.md)
Phase artifacts: `milestones/v1.7.0_gg6-maintenance-phases/`

</details>

<details>
<summary>✅ v1.7.0_gg7-followup Follow-up Debt, Dependency Sweep & Document Cleanup (Phases 39-44) — SHIPPED 2026-11-03</summary>

- [x] Phase 39: Dependabot Absorption & Behaviour Pins (4/4 plans) — completed 2026-11-01
- [x] Phase 40: Helper Client Closing (3/3 plans) — completed 2026-11-02
- [x] Phase 41: Bounded Insert Timeout (3/3 plans) — completed 2026-11-02
- [x] Phase 42: Isolated High-Risk Edits (4/4 plans) — completed 2026-11-02
- [x] Phase 43: Document Fixes & Phase 37 Dispositions (3/3 plans) — completed 2026-11-02
- [x] Phase 44: Release & Publication (5/5 plans) — completed 2026-11-04

Full phase details: [`milestones/v1.7.0_gg7-followup-ROADMAP.md`](milestones/v1.7.0_gg7-followup-ROADMAP.md)
Requirements as shipped: [`milestones/v1.7.0_gg7-followup-REQUIREMENTS.md`](milestones/v1.7.0_gg7-followup-REQUIREMENTS.md)
Milestone audit: [`milestones/v1.7.0_gg7-followup-MILESTONE-AUDIT.md`](milestones/v1.7.0_gg7-followup-MILESTONE-AUDIT.md)
Phase artifacts: `milestones/v1.7.0_gg7-followup-phases/`

</details>

<details>
<summary>✅ v1.7.0_gg8 Gap Closure, Upstream Tail & Release (Phases 45-49) — SHIPPED 2026-11-06</summary>

- [x] Phase 45: Upstream Tail Merge & Dependency Check (6/6 plans) — completed 2026-11-05
- [x] Phase 46: Insert Timeout Limits (5 plans + 1 gap-closure plan) — completed 2026-11-05
- [x] Phase 47: Task Stop & Retry Classification (4 plans + 1 gap-closure plan) — completed 2026-11-06
- [x] Phase 48: Phase 37 Dispositions & Document Fixes (5/5 plans) — completed 2026-11-06
- [x] Phase 49: Release & Publication (5/5 plans) — completed 2026-11-06

Full phase details: [`milestones/v1.7.0_gg8-ROADMAP.md`](milestones/v1.7.0_gg8-ROADMAP.md)
Requirements as shipped: [`milestones/v1.7.0_gg8-REQUIREMENTS.md`](milestones/v1.7.0_gg8-REQUIREMENTS.md)
Milestone audit: [`milestones/v1.7.0_gg8-MILESTONE-AUDIT.md`](milestones/v1.7.0_gg8-MILESTONE-AUDIT.md)
Phase artifacts: `milestones/v1.7.0_gg8-phases/`

</details>

### 🚧 v1.7.0_gg9 #870 Fix Release (In Progress)

**Milestone Goal:** Publish `v1.7.0_gg9` carrying the monotonic MySQL `_version` fix (upstream #870, already committed in quick task 261107-2v4 as `52de1571` and `6ee8df3c`, with its FORK-DELTA row and anchor rows in `4d080ec5`), plus the quick or critical debts left by `v1.7.0_gg8`. It is kept short on purpose, with two phases. Client V1 work, backlog P1–P16, the Confluent `7.9.1-ccs` question, the red upstream-inherited nightly and the `keepFirst`/`putDirect`/JSON `IOException` backlog are out of scope.

**Criteria tags:** *[live]* needs Docker and ClickHouse `latest` × client V2. *[Docker-free]* runs under `testUnit` or as a build or static check with Docker unreachable. *[record]* is a committed evidence file or document whose content is checked. *[operator]* is a user action or decision, confirmed in the user's own words. *[CI]* is read from GitHub Actions.

- [x] **Phase 50: Help Text, Partition Close & Document Fixes** - The `clickhouseClientInsertTimeoutMs` help text states the client V2 progress-after-send limit with its `async=false` scope, and the condition under which ClickHouse drops a retried duplicate, pinned Docker-free. `close(partitions)` reaches the delivery strategy's cleanup in a `finally`, pinned red-first. CHANGELOG and FORK-DELTA describe the #870 fix with its upstream reference, describe `v1.7.0_gg8` as published, and carry no older planning identifier (completed 2026-11-07)
- [ ] **Phase 51: Review, Release & Publication** - `origin/custom_build` is merged into `sync/v1.7.0` (never a rebase). `VERSION` reads `v1.7.0_gg9`, with a dated CHANGELOG entry. A fresh reviewer reads the WR-20/WR-21 fixes and every gg9 change until a round finds nothing. The full suite and `integrationTest` pass on the release tip, and the push happens only on the user's explicit word, with CI green on the published SHA

## Phase Details

### Phase 50: Help Text, Partition Close & Document Fixes

**Goal**: An operator who reads the `clickhouseClientInsertTimeoutMs` help text, the CHANGELOG and FORK-DELTA gets statements that match the code. The help text says that the client V2 progress-after-send limit applies with `async=false`. It also says ClickHouse drops a retried duplicate only under a stated condition, not always. A rebalance that closes partitions still reaches the delivery strategy's cleanup when the proxy task's step throws. The #870 `_version` fix is described with its upstream reference, `v1.7.0_gg8` reads as published, and FORK-DELTA carries no older planning identifier. This is the only phase of the milestone that may edit `src/`, tests, `build.gradle.kts`, `gradle/` or `.github/`.

**Depends on**: Nothing in this milestone. Phase 49 published `v1.7.0_gg8` (`3f09b98d`). Measured 2026-11-07 against the last fetched `origin/custom_build` (`3f09b98d`):
- `git rev-list --left-right --count origin/custom_build...sync/v1.7.0` reads `1 22`, and `3f09b98d` is not an ancestor of the local branch (the merge-in is Phase 51's REL-03);
- the #870 fix (`52de1571`, `6ee8df3c`) and its FORK-DELTA row and two anchor rows (`4d080ec5`, backs-ID `UP-870`) are on the local branch. No CHANGELOG entry exists for it, and `VERSION` reads `v1.7.0_gg8`;
- FORK-DELTA item 13 names the `close(partitions)` residual (no `finally`). `InsertTimeoutHelpTextPinUnitTest` pins the progress clause as a required phrase and has no row for the duplicate clause.

**Requirements**: TMO-01, TMO-02, LIF-01, FIX-01, DOC-01, DOC-02

**Success Criteria** (what must be TRUE):

  1. *[Docker-free]* The `clickhouseClientInsertTimeoutMs` help text states that on client V2 with `async=false`, an insert whose batch has been sent and whose server keeps sending progress headers runs to its natural end (TMO-01). It no longer says ClickHouse drops duplicates unconditionally: it names the condition under which a retried batch is dropped (TMO-02). `InsertTimeoutHelpTextPinUnitTest` pins both new clauses and asserts that the previous progress wording and the unconditional duplicate wording are absent. The `ClickHouseSinkConfig` diff is that documentation string and nothing else, and the client V1 sentences are unchanged.
  2. *[Docker-free]* When `proxySinkTask.onPartitionRemoved` throws inside `ClickHouseSinkTask.close(partitions)`, `deliveryStrategy.close(partitions)` still runs (`try`/`finally`), and the exception still reaches the caller. The pin uses no Mockito and runs with Docker unreachable. It was run red on the unchanged tree, and the result was recorded before the fix. The fix is its own commit with its anchor rows, and FORK-DELTA item 13 no longer lists the residual (LIF-01).
  3. *[record, Docker-free]* An unreleased `1.7.0_gg9` CHANGELOG section and the FORK-DELTA Connector source row describe the monotonic MySQL `_version` fix with its upstream reference (issue #870) and its pin. The CHANGELOG bullet states what changes for a MySQL source with `debeziumCDCEnabled=true`. That includes the rollback consequence: after a rollback of the jar, later events lose to rows written with a `_version` at or above 2^40. Neither document names the quick task. `DebeziumRecordConvertorTest` passes on the phase tip with Docker unreachable (FIX-01; the release-tip run is part of Phase 51's REL-02).
  4. *[record]* FORK-DELTA line 5 and the release-history paragraph describe `v1.7.0_gg8` as published (2026-11-06, merge `3f09b98d`). The `v1.7.0_gg9` wording stays true after the push: no "not yet published", no future tense that publication would falsify, and no SHA of its own merge (DOC-01). An identifier scan of FORK-DELTA (the gg8 `49-id-scan.py` or its successor) finds none of the five older planning identifiers, and no new one (DOC-02).

**Plans**: 4/4 plans complete

Plans:
**Wave 1**
- [x] 50-01-PLAN.md — evidence opened, baseline on the untouched base (read-only fetch, testUnit with Docker unreachable, full suite on `latest` × V2, anchors, id-scan baselines), then the help-text tracer: pin edited first and seen red, the two documentation-string replacements from `50-doc-edits.json`, pin green, three anchor rows, its own commit and gate (TMO-01, TMO-02)

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 50-02-PLAN.md — seven `close(partitions)` cases added to `ClickHouseSinkTaskStopUnitTest` and seen red on the unchanged tree, the `try`/`finally`, the `} finally {` anchor 1 → 2 plus two rows, its own commit and gate, then FORK-DELTA item 13 and the writer row (LIF-01, DOC-02 for item 13)

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 50-03-PLAN.md — one documents commit: the `1.7.0_gg9, Unreleased` CHANGELOG section, FORK-DELTA line 5 and the gg9 paragraph, the #870 row without the task name, item 14's help-text sentence, and rows 48 and 55 and items 14 and 17 without planning identifiers (scoped acceptance, 660 hits); the #870 pin run Docker-free (FIX-01, DOC-01, DOC-02)

**Wave 4** *(blocked on Wave 3 completion)*
- [x] 50-04-PLAN.md — phase gate: cache-busted testUnit with Docker unreachable and one `--rerun` full suite on `latest` × V2 with the 18 named skips, each with a +12 per-testcase delta; the tail gate with `anchor_rows=225`; document scans, scope, nothing pushed, Phase 51 hand-off

**Research flag**: Settle these before planning:
- The exact duplicate condition, taken from ClickHouse documentation and the fork's own measurement. In gg2, `DedupTokenRetryLiveTest` showed that a same-token retry is dropped on a deduplicating engine even when its bytes changed. Candidate facts: a `Replicated*MergeTree` table drops it within `replicated_deduplication_window`, and a non-replicated `MergeTree` only when `non_replicated_deduplication_window` is above 0. Also check whether the token is sent outside exactly-once mode: gg7 Phase 44 read the default path as sending the same token on each attempt. Write only what is documented or measured.
- Which five FORK-DELTA lines carry older identifiers. Re-run the gg8 `49-id-scan.py` (archived in `milestones/v1.7.0_gg8-phases/49-release-publication/`) on the tip; the gg8 audit lists the lines under T-49-04.
- The `close(partitions)` pin seam. Reuse the reflection seam of `ClickHouseSinkTaskStopUnitTest` (no Mockito, because of OpenJ9). If both steps throw, the second exception masks the first. That is the `keepFirst` backlog item and stays out of scope.

**Note**: `ClickHouseSinkConfig` and `ClickHouseSinkTask` are high-risk files (AGENTS.md). Any diff beyond the help text string and the `close(partitions)` `try`/`finally` stops for a user decision. TMO-01 rewrites one required-phrase row of the help-text pin, and its old wording moves to the retired list, so no assertion is lost. Any other assertion change stops for the user. No client V1 work. Each code change is its own commit and revert unit. Before planning, read `origin/custom_build` with a read-only `git fetch` and record whether it moved past `3f09b98d`. A Dependabot merge there changes what Phase 51 merges in.

Phase gate: cache-busted `testUnit` with Docker unreachable, one `--rerun` full suite on `latest` × V2 with the 18 named skips, and the anchors invariant, with the count changed in the same commit as its rows. Nothing is pushed.

### Phase 51: Review, Release & Publication

**Goal**: `v1.7.0_gg9` is published from a branch that already holds the published `v1.7.0_gg8` merge. Nothing local is lost, and the release workflow's baseline sees `v1.7.0_gg8`. The release carries a dated CHANGELOG entry. A fresh reviewer has read the gg8 round-5 fixes (WR-20, WR-21) and every gg9 change. The full suite and the integration tests pass on the tip that is pushed. The push happens only on the user's explicit word, and CI is green on the published SHA.

**Depends on**: Phase 50 (it reviews, gates and publishes Phase 50's outcome together with the #870 fix)

**Requirements**: REV-01, REL-01, REL-02, REL-03

**Success Criteria** (what must be TRUE):

  1. *[record]* Before any gate, `origin/custom_build` is fetched and merged into `sync/v1.7.0` with a merge commit, never by a rebase or a force push. After the merge, `git merge-base --is-ancestor origin/custom_build sync/v1.7.0` succeeds, the left count of `origin/custom_build...sync/v1.7.0` is 0, and the anchors invariant passes on the merged tip. If `origin` moved past `3f09b98d` (for example a Dependabot merge), the record names the commits that came in (REL-03).
  2. *[Docker-free]* `VERSION` reads `v1.7.0_gg9`, set by `bump_version.py` with its `fork-anchors.txt` row in the same commit, and the generated version agrees after `clean`. The heading of the `1.7.0_gg9` CHANGELOG section carries the merge date in UTC. The section lists the #870 fix, the help-text correction and the `close(partitions)` fix, and no bullet claims more than its pin proves (REL-01).
  3. *[record]* The orchestrator spawns a fresh `gsd-code-reviewer`. It reads `315f5de1` (WR-20 and WR-21 in `docs/ROLLOUT-v1.7.0_gg8.md`) and every gg9 change: `src/`, tests, `CHANGELOG.md`, `docs/FORK-DELTA.md` and `VERSION`. Rounds repeat until one finds nothing, at most three unless the user authorises more. Each finding is fixed or recorded with a reason. A finding that needs a `src/`, test, `build.gradle.kts`, `gradle/` or `.github/` change goes back to Phase 50 as gap closure (REV-01).
  4. *[live, Docker-free]* Three checks run on the frozen release tip. A cache-busted full `test` suite on ClickHouse `latest` × client V2 is green, with `SELECT version()` recorded and the #870 pins among the passing cases. `testUnit` passes with Docker unreachable. `integrationTest` runs on `latest` × V2 and is green, or each failure is attributed with evidence (REL-02).
  5. *[operator, CI]* The push happens only after the user gives explicit approval in their own words, directly to the orchestrator. The published SHA has exactly one `tests.yaml` run, and it is green (REL-03).

**Plans**: 3/4 plans executed

Plans:
**Wave 1**
- [x] 51-01-PLAN.md — evidence opened, pre-flight with the read-only recheck, the tree-neutral merge-in of `origin/custom_build` (`3f09b98d`) as the first change, local tag `pre-v1.7.0_gg9`, tail gate on the merge (`PRE_TAG=pre-v1.7.0_gg8`, `anchor_rows=225`); `bump_version.py` to `v1.7.0_gg9` in one two-file commit with its anchors row; the 1.7.0_gg9 CHANGELOG section audited claim by claim against its pins (heading stays `Unreleased`); the FORK-DELTA final pass with row 75, the recount, the after-gg9 numbers measured once, the gate totals and the gg9 release paragraph (REL-01, REL-03)

**Wave 2** *(blocked on Wave 1 completion)*
- [x] 51-02-PLAN.md — orchestrator-only REV-01: fresh `gsd-code-reviewer` per round (agentId recorded, at most three rounds unless the user authorises more) over the gg9 change set and `315f5de1`; reviewer fixes checked before they are applied; a finding that needs code goes back to Phase 50 as gap closure; dispositions with `open: 0`; documents frozen (REV-01)

**Wave 3** *(blocked on Wave 2 completion)*
- [x] 51-03-PLAN.md — the gg9 allow-list generated last from the final tree (7 rows projected, three mutations); on the gated head: tail gate alone, clean generated version, `testUnit` with Docker unreachable, one cache-busted `test --rerun` on `latest` × V2 with the #870 pins among the passing cases, and `integrationTest` with the go decision (REL-02)

**Wave 4** *(blocked on Wave 3 completion)*
- [ ] 51-04-PLAN.md — publication rehearsal without a push (merge message, dry-run merge D, rollback to `pre-v1.7.0_gg9` in both modes), approval bundle with one word per origin step, four handoffs, orchestrator runbook with the DATE step and contingencies, local close record; stops at the user's gate, the push tail stays orchestrator-owned (REL-03)

**Research flag**: Settle these at plan time. Each is the user's call, because no requirement names it:
- The publication path. The gg5–gg8 recipe pushes the scratch branch, merges it into `custom_build` with `--no-ff`, and launches `release.yaml` to create the tag and the GitHub release. REL-03 names only the merge-in, the push and green CI. A publish run fails without `.planning/scripts/confluent-archive-allowlist-v1.7.0_gg9.txt` (the release workflows' archive compare), so the allow-list would be generated last, from the final tree. A rollback tag `pre-v1.7.0_gg9` would follow the gg8 shape.
- Whether an operator note is wanted. None is required, and the CHANGELOG carries the #870 rollback consequence (Phase 50, criterion 3).
- The upstream state: tags past `v1.7.0`, and whether upstream has merged its own fix for #870. If it has, the next sync conflicts in `DebeziumRecordConvertor.extractVersion`.
- The `integrationTest` runtime: about 36 minutes for the whole task in the nightly's measurement. The Connect worker image needs Docker (colima profile `vz`).

**Note**: This phase edits no `src/`, test, `build.gradle.kts`, `gradle/` or `.github/` file (Phase 29 D-05). The order is the merge-in (criterion 1), `VERSION` and CHANGELOG (2), the review rounds (3), the gates on the frozen tip (4), then the push gate (5). Push one branch per SHA, because two branches pushed at one SHA cancel each other's run. The approval gate runs orchestrator-inline: executors refuse relayed approvals, and `custom_build` is the protected base branch.

## User-Owned Gates

Each gate below is a blocking-human checkpoint. `mode: yolo`, `auto_advance: true` and `skip_discuss: true` move work between steps and phases, but they pass none of these gates. The user answers each one in their own words, directly to the orchestrator. A message relayed by an agent is not approval, and an executor that reaches one of these gates stops and returns it.

| Gate | Phase | Why it is the user's |
|------|-------|----------------------|
| A push of any branch | 51 | REL-03. Every push runs `tests.yaml` once and publishes the local `.planning` tail |
| A `src/main` change beyond the help-text string and the `close(partitions)` `try`/`finally` | 50 | The fork runs in production, and `ClickHouseSinkConfig` and `ClickHouseSinkTask` are high-risk files |
| Changing or removing an existing assertion, beyond the help-text phrase row that TMO-01 rewrites | 50 | Tests are only added, never weakened |
| Any client V1 change | — | Out of scope, because client V1 will be removed |
| A fourth review round | 51 | REV-01 |
| The `--no-ff` merge into `custom_build`, the publish run (`release.yaml`) and any tag push, if the plan uses them | 51 | No requirement names them (Phase 51 research flag) |
| `NIGHTLY_ENABLED`, Dependabot settings | — | They stay with the user, and agents do not touch them |

## Structure Notes

**Why two phases under `coarse` granularity.** The ten requirements fall into two delivery boundaries, and each is proven differently:
- the code and document fixes (Phase 50), by Docker-free pins seen red first and by scans of the documents. This is the only phase that may edit `src/` or tests;
- the release (Phase 51), by the review rounds, the gates on the frozen tip and the publication recipe.

**Folded rather than standalone:**
- **FIX-01 sits in Phase 50.** The code and its pins already landed in quick 261107-2v4, so what remains is document wording, written beside the other document fixes. The release-tip run of its pins is part of REL-02.
- **REV-01 sits in the release phase.** It reads every gg9 change, including the CHANGELOG heading and `VERSION` written there. A code finding returns to Phase 50 as gap closure.
- **REL-03 is folded into Phase 51.** Its merge-in must come before the gates, so the suites run on the tree that is pushed, and its push is a single user gate at the end of the same phase. A separate publication phase would hold one requirement and split the merge-in from the gates it protects.

**Order:** the fixes come before the release. Within Phase 50, each code pin lands red before its fix, and the documents follow the code they describe.

**Files shared across phases:**

| File | Phases | Rule |
|------|--------|------|
| `docs/FORK-DELTA.md` | 50 (item 13, the #870 row, lines 5 and 318, identifiers), 51 (review fixes only) | The gg9 wording stays true after the push |
| `CHANGELOG.md` | 50 (unreleased gg9 bullets), 51 (dated heading) | Each bullet states only what a pin proves |
| `.planning/scripts/fork-anchors.txt` | 50 (LIF-01 rows), 51 (`VERSION` row) | Anchor rows change in the same commit as the code |
| `ClickHouseSinkConfig`, `ClickHouseSinkTask` | 50 | High-risk files: the diff is the help text string and the `try`/`finally` only |

## Sync Mechanics (applies to every upstream sync)

- **Scratch branch, not `custom_build`.** All merge and hardening work happens on a scratch branch, with the pre-sync tip tagged `pre-vX.Y.Z-sync`. `custom_build` is published and protected. It moves forward only by a non-force `--no-ff` merge after human approval, which keeps `git revert -m 1` viable.
- **Upstream ref is the tag.** Never use bare `upstream/main`, because a stale `refs/upstream/main` makes it ambiguous.
- **Commit cadence.** No `.planning/` commit is interleaved with in-progress conflict resolution. No dependency bump rides inside the sync commit.
- **Gradle invocation.** Always `env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew ...`. This shell sets the variable to the literal string `"null"`, which breaks Ryuk. Docker is colima (profile `vz`).
- **Gates.** `testUnit` (Docker-free) is the cheap gate. Any two-run gate busts Gradle's cache with `--rerun`. If the full suite goes red on unchanged code, check the `latest` image date first.
- **Pushes.** Pushing any branch triggers `tests.yaml`; a tag push does not (CI-08). Two branches pushed at one SHA still cancel each other.
- **Editing this file by script.** Slice to the target `### Phase N:` section before any find-and-replace. An unanchored replace truncated this roadmap once (`c1480f8f`).

## Backlog

### Phase 999.1: Column.extractColumn drops Nullable for Enum8/Enum16 and Tuple (BACKLOG — scheduled into Phase 19)

**Goal:** Nullable(Enum8/16) values are stored as NULL or shifted (RESEARCH Spike b2, Pitfall 8); multi-field Nullable(Tuple) fails ATTEMPT_TO_READ_AFTER_EOF and single-field Nullable(Tuple) array elements now throw under D-16 (Spike b3); found 2026-10-08, Phase 13 research, deliberately not fixed in Phase 13
**Scheduled:** 2026-10-10 into milestone `v1.7.0_gg2-hardening` as Phase 19 (COLS-08..COLS-11, DEBT-09). The Enum half ships unconditionally. The Tuple half is a go/no-go after a spike. On no-go, COLS-10 updates this entry with the remaining Known cost.
**Requirements:** mapped under Phase 19
**Plans:** planned under Phase 19
**Delivered:** Phase 19 (go), shipped in `v1.7.0_gg2` on 2026-10-14 — `Nullable(Enum8|Enum16)` and `Nullable(Tuple)` round-trip; the discovery WARN is deleted

### Phase 999.2: Test classpath carries org.lz4:lz4-java 1.8.0 beside at.yawk.lz4 (BACKLOG — scheduled into Phase 17)

**Goal:** `testRuntimeClasspath` selects `org.lz4:lz4-java:1.8.0` (via the Confluent 7.9.1 test stack) beside `at.yawk.lz4:lz4-java`, although upstream's capability rule redirects it on `runtimeClasspath` and `integrationTestRuntimeClasspath`; it is test-only and not shipped; it is affected by the 2026-10-07 lz4 advisories, with no fix on that coordinate; fixing it needs a `build.gradle.kts` change outside Phase 14's scope; found 2026-10-09, Phase 14 research
**Scheduled:** 2026-10-10 into milestone `v1.7.0_gg2-hardening` as Phase 17 (DEBT-07)
**Requirements:** mapped under Phase 17
**Plans:** planned under Phase 17
**Delivered:** Phase 17 (DEBT-07), shipped in `v1.7.0_gg2` on 2026-10-14 — excluded from `testRuntimeClasspath` only, pinned by `TestRuntimeClasspathLz4UnitTest`

### Phase 999.3: Rethrown write-failure messages can carry record values (BACKLOG — scheduled into Phase 22)

**Goal:** `ClickHouseWriter.doWriteColValue`'s generic catch rethrows the original exception (kept by Phase 18 D-09 so classification cannot change). For some failures its message embeds the record value (`UUID.fromString`: `Invalid UUID string: <value>`; number parsing: `For input string: ...`), which reaches the Connect task status, the DLQ headers and `doInsertRawBinary`'s two `Error inserting records` ERROR logs. Fixing it means changing the rethrown type or message without changing retriable classification. Found 2026-10-12 in the Phase 18 discussion (D-09)
**Scheduled:** 2026-10-16 into milestone `v1.7.0_gg3-hardening` as Phase 22 (WRT-13, WRT-14, WRT-15). The classification pin (WRT-14) lands and is green on the unchanged writer before the change. WRT-15 marks this entry delivered in the same commit as the writer code.
**Requirements:** mapped under Phase 22
**Plans:** planned under Phase 22
**Delivered:** Phase 22 (WRT-13..WRT-15), shipped in `v1.7.0_gg3` on 2026-10-20: a value-conversion failure names the column, the ClickHouse type and the exception class without the record value; retry classification is pinned by WRT-14

### Phase 999.4: Discovery drops a Tuple element named size or size0 (BACKLOG — scheduled into Phase 26)

**Goal:** `ClickHouseHelperClient.shouldSkipDescribeRow` drops every DESCRIBE row that ends in `.size`, `.size0` or `.null`, so a Tuple element named `size` or `size0` never becomes a Column, and the writer, which iterates `getTupleFields()`, writes a short tuple. Measured on `latest` 26.9.19.9 with client V2 (23-EVIDENCE.md R-01): the insert fails with code 33 `CANNOT_READ_ALL_DATA` and no row is stored, and a silently wrong stored value is reachable when the bytes of the shorter write happen to parse as a longer tuple. Severity: high for an affected table, since the inserts that were run into such tables failed (four shapes, code 32 or 33, `24-COMMAND-EVIDENCE.md` E-15). The server rejects a Tuple element named `null` (code 36), so only `size` and `size0` are affected. Since COLS-14 the unpaired-element WARN names the dropped element at every DESCRIBE. Fix sketch: keep a row that is a declared element of its parent Tuple while still dropping the structural rows `c.name.size`, `d.null`, `d.other.size`, `e.size0` and `e.v.size`. Parent-is-a-Tuple alone is not enough for `Array(Tuple)`, where `e.size0` is the array's offsets row. The fix touches upstream-region `ClickHouseHelperClient`, so it gets its own phase, with a FORK-DELTA row, an anchors row, a live round-trip test and the DESC-05 regression check. It flips the D-04 pin `COLS-14 unpaired-element WARN (D-04, known defect 999.4)`: the element then pairs and no WARN fires. Found 2026-10-20 in the Phase 23 discussion (D-03)
**Scheduled:** 2026-10-21 into milestone `v1.7.0_gg4-hardening` as Phase 26 (DESC-06..DESC-10). The measured defect is wider than this entry's title. `Table.updateParent`'s `SIZE_FIELD_MATCHER` is a second drop site, for `size<digits>` under an Array parent, and the user chose on 2026-10-21 to fix both sites. The live DESCRIBE spike (DESC-06) and the behaviour-preserving extraction of the describe loop (DESC-07) land before the fix. DESC-10 marks this entry delivered in the same commit as the fix.
**Requirements:** mapped under Phase 26
**Plans:** planned under Phase 26
**Delivered:** Phase 26 (DESC-06..DESC-10) on sync/v1.7.0, shipped in v1.7.0_gg4 on 2026-10-23: discovery keeps a declared Tuple element named size, size0 or size<digits> at both drop sites (DescribeTableBuilder and Table.updateParent); rows stored by earlier releases are not repaired

### Phase 999.5: Backslashes in column and element names come out of fromJsonRow doubled (BACKLOG — scheduled into Phase 28)

**Goal:** `ClickHouseFieldDescriptor.fromJsonRow` doubles every backslash before Jackson parses, so a server name with a backslash comes out doubled (`c.a\\nb`), and a Kafka field must use the doubled form for the writer to match it (23-EVIDENCE.md R-02). The D-12 live premise uses the doubled field name. The behaviour is pre-existing, and Phase 23 changes no code or test for it. Fix sketch: decide the intended name form, decode name escapes in upstream-region `fromJsonRow`, add a live round-trip pin for both forms and a rollout note, since operators' field names may depend on the doubled form. Found 2026-10-20 in Phase 23 research (D-20)
**Scheduled:** 2026-10-21 into milestone `v1.7.0_gg4-hardening` as Phase 28 (NAME-01..NAME-07). The canonical form was decided by the user on 2026-10-21: the raw identifier as written in `CREATE TABLE`, with no dual-form alias, and operators rename. The escaped-quote `normalise` pin (NAME-01) lands on the current code first. NAME-07 marks this entry delivered in the same commit as the fix.
**Requirements:** mapped under Phase 28
**Plans:** planned under Phase 28
**Delivered:** Phase 28 (NAME-01..NAME-07) on sync/v1.7.0, shipped in v1.7.0_gg4 on 2026-10-23: names and Enum labels are matched under the raw identifier as written in CREATE TABLE on both clients; a record using the earlier escaped form stores the DEFAULT at the root and fails for a Tuple element; rows stored by earlier releases are not repaired

## Progress

**Execution Order:** Phases execute in numeric order: 50 → 51.

| Phase | Milestone | Plans Complete | Status | Completed |
|-------|-----------|----------------|--------|-----------|
| 50. Help Text, Partition Close & Document Fixes | v1.7.0_gg9 | 4/4 | Complete    | 2026-11-07 |
| 51. Review, Release & Publication | v1.7.0_gg9 | 3/4 | In Progress | - |

---
*Roadmap reorganized at the `v1.7.0_gg8` close: 2026-11-06. Milestone `v1.7.0_gg9` phases 50-51 added: 2026-11-07.*

# Phase 51: local close record for the publication of v1.7.0_gg9

## Status

Local-complete. Plans 51-01 to 51-04 were executed and gated at the head named in E-09, `c931eac48954b827af66fdee08c24a44fec50154` (the last commit outside `.planning` is `9f71953044c5d692053868df6c2d28a989bd80c7`), and the rehearsed tip `7518036abe517e1647f28f820eb3019c9a1e41b9` equals that head outside `.planning` and under `.planning/scripts` (E-12). The publication is pending and human-gated. Nothing was pushed, merged, tagged, dispatched or deleted: origin `custom_build` reads `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e`, no `sync/*` or `scratch/*` head, no `v1.7.0_gg9` tag and no `pre-v1.7.0_gg9` tag exists on origin, no remote branch contains the local tip, and the CHANGELOG heading still reads `# 1.7.0_gg9, Unreleased`. The local tag `pre-v1.7.0_gg9` names `3f09b98d` and is not on origin.

## Requirement status

| Requirement | Status | Evidence |
|-------------|--------|----------|
| REV-01 | satisfied locally | E-05 to E-07: two fresh-context review rounds (agent ids `a5c3f5202b7a95c49`, `a0b94d49fa9e08ae5`, distinct), 6 findings, 2 fixed, 4 deferred with owner and re-open trigger, 0 open, the documents frozen; `315f5de1` was read by the reviewer; to be confirmed by the phase verifier |
| REL-01 | satisfied locally EXCEPT the date clause | E-02 to E-04: `VERSION` `v1.7.0_gg9` through the bump script with its anchors row in one commit, the generated constant agrees after `clean`, the CHANGELOG section audited under the `Unreleased` heading, FORK-DELTA final. The heading of the `1.7.0_gg9` section reads `Unreleased` and carries the UTC merge date only after the orchestrator's DATE commit, so the date clause is `tail-pending (DATE commit before U1)` and is not claimed |
| REL-02 | satisfied locally | E-08 to E-11: the gg9 allow-list (8 exact rows, no wildcard) generated last from the final tree, compare exit 0 `RESULT: PASS` and three mutations red; tail gate `result=PASS`; `testUnit` with Docker unreachable 2352 tests; one full suite on `latest` with client V2 2955 tests, 0 failures, 18 named skips; `integrationTest` 55 cases passed on `-PjavaVersion=21` (the default OpenJ9 17 toolchain cannot start the test process); go decision `go`. The runner repeats the compare in U2 |
| REL-03 | pending, human-gated | its merge-in clause is satisfied locally by E-01 (merge commit `74ab0caa`, left count 0, anchors invariant passing, local tag `pre-v1.7.0_gg9`); its push and green-CI clauses are completed only by the orchestrator-inline tail and `51-RELEASE-RECORD.md`. E-12 is the rehearsal, E-13 the bundle, runbook and handoffs; E-14 to E-17 are the pending handoff records |

## Success criteria

| Criterion | Status | Evidence |
|-----------|--------|----------|
| 1. merge-in of `origin/custom_build` by a merge commit, left count 0, anchors invariant | met locally | E-01 |
| 2. `VERSION`, generated version, CHANGELOG heading date and content | met locally except its date clause, `tail-pending (DATE commit before U1)` | E-02, E-03, E-04 |
| 3. fresh independent review, findings fixed or recorded | met locally | E-05, E-06, E-07 |
| 4. full suite, `testUnit` without Docker, `integrationTest`, allow-list | met locally, with the human-judgment items below | E-08 to E-11 |
| 5. approval in the user's own words, exactly one green `tests.yaml` run on the published SHA | pending, human-gated | E-12 is the rehearsal, E-13 the bundle; the remaining gates are the words G3, G3b, G4, G5, G6a and G6b |

Human-judgment items, not passed gates, put to the user in the bundle: `integrationTest` is green only on Java 21 (bundle question (2)); the 8 `ExactlyOnceTest` cases skipped on a standalone ClickHouse (question (3)); one suite was run, not two (question (3)); the review end state and the four deferred findings (question (1)).

## Deferred must-haves (satisfied only after the user's direct words)

These must-haves of ROADMAP criterion 5 are satisfied only in the orchestrator-inline tail, after the user's direct words, and recorded from E-19 on (E-18 is this record):

1. the user's direct approval in their own words for each step, G3 to G6b, recorded verbatim with who received it;
2. the DATE commit that gives the CHANGELOG heading the UTC merge date (line 1 of `CHANGELOG.md` only), before U1;
3. one green `tests.yaml` run on `X0`, the SHA pushed to `sync/v1.7.0`;
4. a green scratch dry run of `release.yaml` from `sync/v1.7.0` with baseline `v1.7.0_gg8`, when the user keeps it;
5. `custom_build` a non-force `--no-ff` merge `M'` whose tree equals the rehearsed tip (except line 1 of `CHANGELOG.md`);
6. exactly one green `tests.yaml` run on the published SHA `M'` before the publish run;
7. the tag `v1.7.0_gg9` and the GitHub release, created by the `release.yaml` publish run;
8. `pre-v1.7.0_gg9` pushed by name after it, and `sync/v1.7.0` deleted from origin, each on its own word;
9. `51-RELEASE-RECORD.md` and evidence E-19 onward.

Freeze rule: these must-haves hold only for a pushed tip equal to the gated head `c931eac48954b827af66fdee08c24a44fec50154` outside `.planning` and under `.planning/scripts`, line 1 of `CHANGELOG.md` excepted. Any other later change outside `.planning` re-opens plan 51-02 and re-runs plan 51-03 Tasks 1 to 3 and plan 51-04 Task 1 on the new head first; the bundle is void and every approval for the older head is asked again.

## Why this is the honest shape

Executors cannot receive the user's direct word (they refuse relayed approvals), and `custom_build` is the protected base branch under the project's own rule, so the part of the phase that publishes can only be prepared and rehearsed by an executor. The phase checkbox stays unchecked and REL-03 stays Pending until the tail evidence shows the publication. Verification of this phase should read `human_needed` for criterion 5 and for the date clause of criterion 2.

## Wording changes for the orchestrator

This phase edits none of these files (no plan edits ROADMAP.md, REQUIREMENTS.md or STATE.md); the orchestrator applies them.

1. ROADMAP Phase 51 `**Plans**` block: four plans under the four wave headers, `4/4 plans executed` once this plan's summary is committed, and the plan 51-03 line saying `8 rows` (measured, E-08) where it says `7 rows projected`. The Phase 51 box stays unchecked.
2. REQUIREMENTS.md traceability: REL-03 stays `Pending` until `51-RELEASE-RECORD.md` exists. The REV-01 and REL-02 checkboxes flip only after the verifier has read the evidence (REL-02's box is already checked by plan 51-03's bookkeeping), and the REL-01 checkbox flips only after the DATE commit exists.
3. STATE.md `Operator Next Steps`: point at `51-APPROVAL-BUNDLE.md` (present it verbatim, then run the tail inline from `51-ORCHESTRATOR-RUNBOOK.md` on the user's direct words); the phase is local-complete and NOT complete.
4. ROADMAP Phase 51 Note: the allow-list count is 8 rows with `changed 8 same 7507` (the extra row is `DebeziumRecordConvertor$1.class`, the synthetic enum switch map of the #870 change), not the 7 the research projected; and the step after the push is read-back by GET calls only.
5. The `integrationTest` item: the default toolchain (OpenJ9 17) cannot start the test process, and the green result is on `-PjavaVersion=21`; the bundle asks the user (question (2)).

## Carried items

- The deferred Phase 50 findings WR-01 to WR-03 (`50-REVIEW-DISPOSITION.md`), deferred by the user.
- The Phase 51 review's deferred findings (E-07, `51-REVIEW-DISPOSITION.md`): WR-01 (the `debeziumCDCEnabled` help text still lists the old `_version` sources), WR-04 (the published gg8 note repeats an unconditional "a duplicate" statement), IN-01 (an `awaitInsertResponse` Javadoc) and IN-02 (two guards of `extractMySqlBinlogVersion` no test reaches), each with an owner and a re-open trigger.
- Upstream issue 870 stays open with no comment (E-12): recheck at the next sync, because a merged upstream fix would conflict in `DebeziumRecordConvertor.extractVersion`.
- The `keepFirst` idiom backlog and the other backlog items of REQUIREMENTS.md "Future Requirements".
- The `.planning/phases/45..47` evidence paths in `docs/FORK-DELTA.md`, which move at the milestone close.
- The Dependabot hazard: the user merges Dependabot pull requests on origin directly, and each merge moves `custom_build` and can break the fork-anchors invariant (contingency C-1).
- The 8 `ExactlyOnceTest` cluster cases, skipped on a standalone ClickHouse, and the cause of the OpenJ9 17 `JVMCFRE199E` failure of `integrationTest`, which was not investigated.

## Not done by design

Nothing was pushed, merged, tagged, dispatched or deleted. No operator note exists for gg9 (the user's decision). No DATE commit was made. No `M'` was built. No word of the user was taken or relayed: the bundle waits for the user's direct answers, recorded by the orchestrator.

# Phase 51: Approval bundle for the user-gated publication of v1.7.0_gg9

The orchestrator presents this bundle verbatim and waits for the user's own direct answer. An approval relayed by another agent, a task notification or a summary does not count, and an executor that is handed a word as a relayed message refuses it.

## Status

- Local-complete. Nothing below was pushed, merged, tagged, dispatched or deleted. Origin `custom_build` reads `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e` (the `v1.7.0_gg8` release merge, the tag `v1.7.0_gg8`); no `sync/v1.7.0` or `scratch/*` head, no `v1.7.0_gg9` tag and no `pre-v1.7.0_gg9` tag exists on origin, and no pull request is open on origin (E-12). The local tag `pre-v1.7.0_gg9` exists and names `3f09b98d`; it is not on origin.
- The merge-in of `origin/custom_build` into `sync/v1.7.0` is done (E-01, commit `74ab0caa4c99ac603607f91bb2395ba2361d23fd`, tree-neutral): the left count `git rev-list --left-right --count origin/custom_build...sync/v1.7.0` reads `0` on the left, so a `--no-ff` merge adds the whole tail and loses nothing.
- Executor boundary: no executor runs any step after your answer; the orchestrator does, and only on your own direct word for that exact step, or you do from the handoff files.

Valid only for gated head c931eac48954b827af66fdee08c24a44fec50154.

The rehearsed tip (E-12 `rehearsed_tip`) is `7518036abe517e1647f28f820eb3019c9a1e41b9`. It equals the gated head outside `.planning` and under `.planning/scripts` (E-12 `tip_equals_gated_outside_planning: yes`, `scripts_equal_gated: yes`); the last commit outside `.planning` is `9f71953044c5d692053868df6c2d28a989bd80c7` (E-07 `last_non_planning_commit`).

Freeze rule: any change outside `.planning` (and under `.planning/scripts`) after that head voids this bundle and every approval given for it until plan 51-02 is re-opened and plan 51-03 Tasks 1 to 3 and plan 51-04 Task 1 are re-run on the new head. The single permitted change is the one-line date commit (line 1 of `CHANGELOG.md` only), made by the orchestrator on the push day and checked narrowly by the runbook step DATE.

The figures below were measured by command (evidence entries E-01 to E-12 in `51-COMMAND-EVIDENCE.md`). Counts of commits grow with every later commit under `.planning`; the pre-checks of the handoff files print the live ones.

## Gates and what each word authorises

| Gate | Evidence | What it proved | Result |
|------|----------|----------------|--------|
| Merge-in and tail gate | E-01 | `origin/custom_build` merged by a merge commit (no rebase, no force), tree-neutral, one commit came in (`3f09b98d`); the tail gate on the merge passed (`anchor_rows=225`); local tag `pre-v1.7.0_gg9` on `3f09b98d` | pass |
| Bump | E-02 | `VERSION` reads `v1.7.0_gg9` through `bump_version.py` with its anchors row in the same commit; the generated constant agrees after `clean`; the baseline pipe now selects `v1.7.0_gg8` | pass |
| CHANGELOG audit | E-03 | the `1.7.0_gg9` section under the `Unreleased` heading, 23 claims audited against their pins, released sections untouched | pass |
| FORK-DELTA numbers | E-04 | row 75, the recount (`identical=29 import_only=14 modified=20 new=10 differ=44`), the after-gg9 numbers and the gate totals measured once on the release tip | pass |
| Review | E-05, E-06, E-07 | two rounds by fresh `gsd-code-reviewer` agents (`a5c3f5202b7a95c49`, `a0b94d49fa9e08ae5`): round 1 found 6 findings (0 critical, 4 warning, 2 info), round 2 found none; 2 fixed, 0 rejected, 4 deferred, 0 open; documents frozen at `0c1e8362` | pass |
| Allow-list | E-08 | the allow-list `confluent-archive-allowlist-v1.7.0_gg9.txt` has 8 exact rows and no wildcard row, generated last from clean rebuilds of `v1.7.0_gg8` and of the tip; compare exit 0, `RESULT: PASS`, `exit 0, 0 unallowed, 0 stale rows`; three mutations turned it red | pass |
| Docker-free gate | E-09 | gated head `c931eac4`: tail gate `invariants: provenance_paths=11 anchor_commits=359 anchor_rows=225 marker_commits=377 anchor_exempt=0 result=PASS`; `testUnit` with Docker unreachable 2352 tests, 0 failures, 2 skipped | pass |
| Full suite | E-10 | one cache-busted `test --rerun` on ClickHouse `latest` with client V2: 2955 tests, 0 failures, 0 errors, 18 skipped (`named=7 state_mismatch_cases=11 unexpected=0`); `SELECT version()` `26.10.3.7` on the image `clickhouse/clickhouse-server@sha256:739e099abd1157390960a59e4532d21781d8fde57e6e4151cb920ea02c30b1ce`, one digest before and after, equal to Phase 50's | pass |
| `integrationTest` | E-11 | on `-PjavaVersion=21`: 64 cases in the XML, 55 passed, 0 failures, 0 errors, 9 skipped; go decision `go` (see questions (2) and (3) for the two deviations) | pass |
| Rehearsal | E-12 | the dry-run merge `D` of the tip onto `3f09b98d` and the rollback to `pre-v1.7.0_gg9` in a throwaway worktree, in both modes, `rehearsal: PASS`; the text the release adds states the `_version` rollback consequence and no data-destroying command | pass |

| Word | Who | What it is | What it authorises |
|------|-----|------------|--------------------|
| G3 | you: your direct "go" | the approval of questions (1) to (11) for THIS head | U1 only: the push of `X0` (the tip of `sync/v1.7.0` after the date commit) to the throwaway branch `sync/v1.7.0`, and its one `tests.yaml` run |
| G3b | you: your own word for the dry run | the `release.yaml` dry run dispatched from `sync/v1.7.0` | U2 only: the dispatch of `release.yaml` from `sync/v1.7.0` with `dry_run` ticked |
| G4 | you: your own "publish" after a green U1 (and U2 when kept) | the go to build the merge commit `M'` | the orchestrator's build of `M'` (detached on `3f09b98d`, never on the local `custom_build`) and U3 only: the non-force push of `M'` to `custom_build` and its one `tests.yaml` run |
| G5 | you: after `M'`'s single green `tests.yaml` run | the go to publish | U4 only: the publish dispatch of `release.yaml` from `custom_build` |
| G6a | you: your own word after the publish run was read back | the rollback tag | U5a only: the push of the tag `pre-v1.7.0_gg9` by name |
| G6b | you: your own word, answer to question (8) | the deletion of the throwaway branch `sync/v1.7.0` on origin | U5b only: the deletion of `refs/heads/sync/v1.7.0` |

One origin step per word: a word authorises the step in its row and nothing after it, and you may run any step yourself from its handoff file instead. You give each word directly to the orchestrator; a word relayed by another agent, a task notification or a summary is refused and the question is asked again. The orchestrator records each word verbatim with who received it. Nothing is pushed before G3. The date commit is not a gate: answer (6) only names the push day.

## What U1 publishes

Pushing the throwaway branch publishes every commit on no origin ref, the `.planning` history included, and deleting the branch later does not unpublish them. At the rehearsal (E-12 `unpublished_commits_now`) that count is 81 (80 at the rehearsed tip itself, 81 after the merge-message commit; each later commit under `.planning` adds one, and the U1 pre-check prints the live count). Against `3f09b98d` at the rehearsed tip: outside `.planning` 9 files changed, 456 insertions and 56 deletions (3 `src/main` files with 80 insertions and 18 deletions, 3 `src/test` files, `CHANGELOG.md`, `VERSION` and `docs/FORK-DELTA.md`); inside `.planning` 184 files changed, 10675 insertions and 366 deletions. The changed paths outside `.planning`:

```text
M	CHANGELOG.md
M	VERSION
M	docs/FORK-DELTA.md
M	src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkConfig.java
M	src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTask.java
M	src/main/java/com/clickhouse/kafka/connect/sink/data/convert/DebeziumRecordConvertor.java
M	src/test/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTaskStopUnitTest.java
M	src/test/java/com/clickhouse/kafka/connect/sink/InsertTimeoutHelpTextPinUnitTest.java
M	src/test/java/com/clickhouse/kafka/connect/sink/data/convert/DebeziumRecordConvertorTest.java
```

The release changes no workflow file (`git diff v1.7.0_gg8 HEAD -- .github` is empty), so both workflows are those that ran for gg8; the dry run is the first runner build of the `v1.7.0_gg8` tag as a baseline.

## Questions for the user

Eleven questions need an answer. Questions (1) to (3) are review and test judgment items you may overrule, (4) to (8) are about the steps, and (9) to (11) are a standing request and two items of information.

(1) The review end state: two rounds, 6 findings, 2 fixed, 4 deferred, 0 open (`51-REVIEW.md`, `51-REVIEW-DISPOSITION.md`). The deferred items are WR-01 (the `debeziumCDCEnabled` help text still lists the old `_version` sources; a known limit recorded in FORK-DELTA), WR-04 (the published gg8 note row T8 repeats an unconditional "a duplicate" statement; the note stays as published), IN-01 (an `awaitInsertResponse` Javadoc) and IN-02 (two guards of `extractMySqlBinlogVersion` no test reaches). You answered "Defer all three (Recommended)" for WR-01, IN-01 and IN-02 and "Leave the note as published (Recommended)" for WR-04 (E-06); no G1 or G2 answer is outstanding. Do you accept the end state? An answer of no re-opens plan 51-02 and every later gate, with nothing pushed.

(2) `integrationTest` (E-11): green, 55 cases passed, 0 failures, but only on `-PjavaVersion=21` (Homebrew OpenJDK 21.0.12.1). On the default OpenJ9 17 toolchain the test process could not start (`JVMCFRE199E bad major version 65.0`, an environment result whose cause was not investigated). No failure needed attribution (`it_failure_attribution: none`). Do you accept the result on Java 21?

(3) The 8 `ExactlyOnceTest` cases skip on a standalone ClickHouse (`assumeTrue(isCluster || isCloud)` with `CLICKHOUSE_CLUSTER_NAME` unset) and `ClickHouseCloudTest` skips without cloud properties, so exactly-once cluster behaviour was not exercised by `integrationTest` in this run. The release changes no exactly-once code path, but the cases did not run. Do you accept that, or do you want a cluster run first (local, nothing pushed, about the same wall time)? Also: one full suite was run (PL-2), not two; is a second equal suite (about 3.5 minutes) wanted before the push?

(4) The optional release dry run U2 is kept (PL-1), as its own word G3b. It builds the archive twice (the `v1.7.0_gg8` baseline is built on a runner for the first time), compares them under the gg9 allow-list, and creates and deletes a throwaway draft release; it creates no tag. Do you want it, to be given after U1's `tests.yaml` run is green, or do you skip it and go to G4? A defect that shows before the compare step on the runner is a CI-only finding that returns to its phase as a gap, because this phase edits no `.github/` file.

(5) U1 publishes the unpublished commits including the `.planning` history (the section above): confirmed? Deleting the branch later does not unpublish any commit, and U3 puts the whole `.planning` tree on the default branch.

(6) The push day. Which UTC date should the merge carry? On that day, before U1, the orchestrator makes the one-line date commit: line 1 of `CHANGELOG.md` changes from `# 1.7.0_gg9, Unreleased` to `# 1.7.0_gg9, <that date>` and nothing else (checked: numstat `1 1 CHANGELOG.md`, the rest of the file identical, no planning identifier). It needs `date -u +%F` to equal that day. UTC today reads `2026-11-07` (E-12); if U3 slips to another UTC day, a second date commit and a new `X0` are needed (contingency C-7).

(7) The rollback tag `pre-v1.7.0_gg9` names `3f09b98d`, the published gg8 merge (the same commit as the tag `v1.7.0_gg8`). It is pushed by name only after the `tests.yaml` run on `M'` finished (G6a). The rollback is forward only: a new commit that restores the tree of the tag, never a force-push, and the `v1.7.0_gg8` release asset is redeployed. After a rollback, MySQL rows written with a `_version` at or above 2^40 outrank later events of the rolled-back jar, as the CHANGELOG says. Do you accept that consequence?

(8) After the publish is read back and the tag is pushed, delete the throwaway `sync/v1.7.0` (G6b, its own word), or keep it? Deleting it unpublishes nothing: its commits are reachable through `custom_build`. The orchestrator asks again at that point.

(9) Do not merge any pull request on origin (Dependabot's included) before `M'` lands: each merge moves `custom_build`, which voids the gates and diverges the tip (contingency C-1). `origin_open_prs_now` reads none (E-12). No agent comments on, closes or merges any pull request.

(10) Upstream (recheck 3, E-01 and E-12): the newest tag is `v1.7.0`, `main` reads `83808df9a0993cf49b2ceaa4633c782e550c0180`, pull requests 861, 855 and 854 are open and 788 is closed, all unmerged and unchanged since the first read; upstream issue 870 is open with no comment. A merged upstream fix of issue 870 would conflict in `DebeziumRecordConvertor.extractVersion` at the next sync. If a tag past `v1.7.0` appears before U3, the orchestrator puts it to you: publish gg9 first, or sync first. Anything to add?

(11) There is no operator note for gg9, by your decision at plan time; the CHANGELOG section and `docs/FORK-DELTA.md` carry the `_version` rollback consequence instead, and the rehearsal checked that the added text holds no instruction that empties a table or destroys data. Confirmed?

## What the release makes permanent

U1 publishes every commit since `3f09b98d`, the `.planning` history included. U3 moves `custom_build`, the default branch. U4 creates a GitHub release and a tag that only you can delete. U5a pushes a tag. U5b deletes a branch. The rollback path is forward only: a new commit that restores the tree of `pre-v1.7.0_gg9`, never a force-push. `release.yaml` publishes only from `custom_build`; any other ref is always a dry run, whatever the input says.

The exact commands, one per word (pre-checks, expected results and reporting are in the handoff files):

```sh
# DATE (orchestrator, no gate; on the push day of answer (6), before U1): edit line 1 of CHANGELOG.md, commit that file alone
# G3 -> U1, from 51-USER-DISPATCH-1-SCRATCH-DRYRUN.md
git push origin "${X0}:refs/heads/sync/v1.7.0"
# G3b -> U2, same file
gh workflow run release.yaml -R ne1r0n/clickhouse-kafka-connect --ref sync/v1.7.0 -f dry_run=true
# G4 -> build M' (orchestrator, detached, local only) and U3, from 51-USER-DISPATCH-2-CUSTOM-BUILD-PUSH.md
git push origin "${M}:refs/heads/custom_build"
# G5 -> U4, from 51-USER-DISPATCH-3-PUBLISH.md (dry_run false)
gh workflow run release.yaml -R ne1r0n/clickhouse-kafka-connect --ref custom_build -f dry_run=false
# G6a -> U5a, from 51-USER-DISPATCH-4-PRETAG-CLEANUP.md
git push origin refs/tags/pre-v1.7.0_gg9
# G6b -> U5b, same file
git push origin --delete refs/heads/sync/v1.7.0
```

No handoff pushes the tag `v1.7.0_gg9` (the publish run creates it) and none uses a force, tags, all or mirror option.

## What happens after each word

- G3 and your answers to the questions: the orchestrator re-reads origin and upstream (the recheck block), records your words verbatim with who received them, makes the DATE commit on the push day you name, runs the freeze checks on `X0`, then runs U1 and waits for exactly one green `tests.yaml` run on the pushed SHA. A red run or two runs is a stop.
- G3b: U2, the dry run from `sync/v1.7.0`: green means the notice `Baseline: v1.7.0_gg9 is compared with v1.7.0_gg8 under .planning/scripts/confluent-archive-allowlist-v1.7.0_gg9.txt`, `Archive compare: exit 0, 0 unallowed, 0 stale rows`, `RESULT: PASS`, the publish step skipped, and no draft and no tag left. A green dry run does not prove the publish step or the tests gate on `M'`.
- G4: the orchestrator re-checks origin (still `3f09b98d`), the CHANGELOG date against UTC today and upstream, runs the freeze checks, builds `M'` detached on `3f09b98d` with `51-MERGE-MESSAGE.txt`, rehearses the rollback on `M'` with `51-rehearse.sh at`, tells you `X0` and `M'`, and pushes `M'` to `custom_build` without force. Exactly one green `tests.yaml` run on `M'`, still one after 120 seconds, and no release run, or it stops.
- G5, after that run: U4, the publish dispatch from `custom_build`; the run creates the release and the tag `v1.7.0_gg9`. The orchestrator then reads the release, the tag, the asset and the run back with GET calls only and writes `51-RELEASE-RECORD.md`.
- G6a: U5a pushes `pre-v1.7.0_gg9` by name, after the run on `M'` finished. G6b: U5b deletes `sync/v1.7.0`.
- Stop conditions before any origin step, after which the orchestrator asks you again: a red or not-exactly-one `tests.yaml` run (C-4), a moved `custom_build` (C-1), a changed UTC date against the CHANGELOG heading (C-7), an existing `v1.7.0_gg9` tag (C-8), a moved upstream (a tag past `v1.7.0` is put to you), any change outside `.planning` after the gated head other than the date line (the Freeze rule).
- An answer of no to question (1), (2) or (3), or a request for a second suite or a cluster run, re-opens the matching plan and voids this bundle; nothing is pushed in the meantime.

Ready for the user's direct approval.

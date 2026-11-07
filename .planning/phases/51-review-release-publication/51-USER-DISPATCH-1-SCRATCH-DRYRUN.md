# A release dry run from the scratch branch: Phase 51, handoffs U1 and U2 (user-gated)

This document asks for one push to origin (U1, word G3) and one workflow dispatch (U2, its own word G3b). The orchestrator runs each of them only after your direct word for that exact step, one step per word; you may run either yourself instead, with your own account, in a clone that holds the branch `sync/v1.7.0`. No agent acts on a relayed approval, a task notification or a summary: only your own message to the orchestrator counts, and an executor that is handed a word as a relayed message refuses it. The document asks for no secret: you need no token beyond your own signed-in account, and every environment-specific value is an angle-bracket value.

It is the first of four handoffs: this one (U1 and U2), then `51-USER-DISPATCH-2-CUSTOM-BUILD-PUSH.md` (`M'` and U3), `51-USER-DISPATCH-3-PUBLISH.md` (U4) and `51-USER-DISPATCH-4-PRETAG-CLEANUP.md` (U5a and U5b). Start only after your own direct answer to `51-APPROVAL-BUNDLE.md`.

## Status

- Nothing was pushed or dispatched by any agent. Origin `custom_build` reads `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e` (E-12 `origin_custom_build_now`), the left count `git rev-list --left-right --count origin/custom_build...sync/v1.7.0` reads `0` on the left, and no `sync/v1.7.0` ref, no `v1.7.0_gg9` tag and no `pre-v1.7.0_gg9` tag exists on origin. `pre-v1.7.0_gg9` is a local tag on `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e` and is not on origin.
- What the local gate proved on the gated head `c931eac48954b827af66fdee08c24a44fec50154` (the last commit outside `.planning` is `9f71953044c5d692053868df6c2d28a989bd80c7`): the allow-list of 8 exact rows covers all 8 archive differences and the compare exits 0 with `RESULT: PASS` (E-08); the tail gate reads `result=PASS` and `testUnit` with Docker unreachable passes 2352 tests (E-09); one full suite passes 2955 tests against one pinned ClickHouse `latest` image, client V2 (E-10); `integrationTest` passes 55 cases on Java 21 (E-11); a `--no-ff` merge rehearsal of the tip onto `3f09b98d` and the rollback to `pre-v1.7.0_gg9` pass in both modes (E-12).
- What only a runner can show: the full-history checkout with tags, `git worktree add` of the tag `v1.7.0_gg8` on the runner, the baseline build with that tag's own wrapper, the compare chain with the gg9 allow-list, and the upload of the compare report. U1 (`tests.yaml`) and U2 (`release.yaml`) are the first runner runs of this release, and U2 is the first runner build of the `v1.7.0_gg8` tag as a baseline.
- Not proven by the local gate, so yours to weigh: (a) `integrationTest` passed only on Java 21 and its 8 `ExactlyOnceTest` cases skipped (bundle questions (2) and (3)); (b) the CHANGELOG heading carries the push day only after the orchestrator's date commit; (c) every GitHub behaviour named below as an expectation is unverified until the steps show it.

## What you decide

- Pushing the throwaway branch publishes every local commit on no origin ref, the `.planning` history and the tree-neutral merge of `3f09b98d` included, and deleting the branch later does not unpublish them. The figure at the rehearsal was 81 commits (E-12 `unpublished_commits_now`); it grows with every later commit under `.planning`. The live figures are `git rev-list --count 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e.."${X0}"` and `git rev-list --count "${X0}" --not --remotes=origin`, once you have `X0`.
- The workflow `tests.yaml` runs once on the push, because it triggers on pushes of any branch.
- The pushed SHA must be held by no other origin branch. Two refs at one SHA share a concurrency group (keyed by the SHA, with cancel-in-progress), and one run cancels the other.
- The branch is named `sync/v1.7.0`, as the merge subject says. Any ref other than `custom_build` makes `release.yaml` a dry run whatever the `dry_run` input says, and no such branch exists on origin today.
- The dry run (U2) is its own word G3b. A defect that shows before the compare step (checkout, worktree, baseline build, upload) is a CI-only finding: this phase edits no `.github/` file, so the finding returns to its phase as a gap, and you decide whether to authorise a `.github/` exception.
- The allow-list is valid for exactly the gated tree. The pushed SHA may differ from the gated head only under `.planning` outside `.planning/scripts`, and in line 1 of `CHANGELOG.md` (the date commit); pre-checks 4 to 6 enforce it. Any later change of `src`, `build.gradle.kts`, `gradle`, `docs`, `VERSION` or a `.planning/scripts` file voids the approval until the gates are re-run.
- Do not merge any pull request on origin (Dependabot's included) before `M'` is pushed: a merge moves `custom_build` and diverges the tip you push here. No agent comments on any pull request.
- Banned on every push of this phase: the force, tags, all and mirror options. Never create a tag named `v1.7.0_gg9`, here or anywhere: the publish run creates it.

## Before you push

Run these in the repository that holds `sync/v1.7.0`. Each has an expected result; on any other result, push nothing and tell the orchestrator. If `custom_build` moved, push nothing and tell the orchestrator (contingency C-1): it merges `origin/custom_build` into `sync/v1.7.0` (never a rebase), checks the landed lines against the anchors, runs the gates again and asks you whether to absorb or hold.

1. The recheck block, read-only: `python3 -I .planning/phases/51-review-release-publication/51-recheck.py --expect origin_custom_build=3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e origin_release_tags=none origin_sync_scratch_heads=none origin_open_prs=none` ends `recheck: OK`, its `left_right` starts with `0 `, its `upstream_newest_tag` is `v1.7.0` and its `upstream_main` is `83808df9a0993cf49b2ceaa4633c782e550c0180`. A new open pull request is told to you; an upstream tag past `v1.7.0` is put to you (publish gg9 first, or sync first).
2. `git merge-base --is-ancestor 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e sync/v1.7.0 && echo contains-gg8` prints `contains-gg8`. Without it the runner would select the `v1.7.0_gg7` baseline and the compare would fail.
3. `X0=$(git rev-parse sync/v1.7.0)` and `git cat-file -t "${X0}"` prints `commit`.
4. `git diff --quiet c931eac48954b827af66fdee08c24a44fec50154 "${X0}" -- . ':(exclude).planning' ':(exclude)CHANGELOG.md' && echo same-as-gated` prints `same-as-gated`.
5. The date line: `git diff --numstat 9f71953044c5d692053868df6c2d28a989bd80c7 "${X0}" -- CHANGELOG.md` prints `1`, a TAB, `1`, a TAB and `CHANGELOG.md`; `git show "${X0}:CHANGELOG.md" | head -1` prints `# 1.7.0_gg9, <the push day>`; and `date -u +%F` equals that date. A difference means the push day slipped: stop (contingency C-7).
6. `git diff --quiet c931eac48954b827af66fdee08c24a44fec50154 "${X0}" -- .planning/scripts && echo scripts-same-as-gated` prints `scripts-same-as-gated`. The allow-list and the anchors file are under `.planning/scripts` and the release run reads them.
7. The hygiene scan of every file added or modified since `3f09b98d`: `git diff --name-only --diff-filter=AM -z 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e "${X0}" | xargs -0 python3 -I .planning/phases/51-review-release-publication/51-hygiene-check.py` prints only the nine default-mode hits known at the rehearsal (false positives of the pattern set in older text and in plan-time files; `51-COMMAND-EVIDENCE.md` E-13 `known_default_hits` lists them by file and line) and no tenth. Any other hit: stop.
8. The live unpublished-commit count: `git rev-list --count "${X0}" --not --remotes=origin` prints a number at or above 81; tell it to the user together with the figure of bundle question (5).
9. `git ls-remote origin | grep "${X0}"` prints nothing, and `git ls-remote --heads origin sync/v1.7.0` prints nothing.
10. `git ls-remote --tags origin 'v1.7.0_gg9*' 'pre-v1.7.0_gg9*'` prints nothing and `git tag -l 'v1.7.0_gg9'` prints nothing.

## Push (U1, word G3)

```sh
git push origin "${X0}:refs/heads/sync/v1.7.0"
```

That is the one command, with a plain refspec (the braces matter in zsh). Then wait for the run of `tests.yaml` on that SHA, six to ten minutes, and read it with a GET call:

```sh
gh api "repos/ne1r0n/clickhouse-kafka-connect/actions/runs?head_sha=${X0}" --jq '[.workflow_runs[] | [.name, .path, .event, .conclusion]]'
```

Expect exactly one run for the SHA, a `tests.yaml` run (event `push`) with the conclusion `success`, still exactly one after 120 seconds, and no `release.yaml` run. A red run, or two runs: stop and do not dispatch. Poll in a bounded loop (there is no `timeout` binary on this host), for example `python3 -I` calling the command once a minute for forty minutes at most.

## Dispatch (U2, word G3b)

In the GitHub Actions UI open the workflow `Release` (file `release.yaml`) and press Run workflow with "Use workflow from" set to `sync/v1.7.0`, **never `custom_build`**, and the input `dry_run` ticked. Or run:

```sh
gh workflow run release.yaml -R ne1r0n/clickhouse-kafka-connect --ref sync/v1.7.0 -f dry_run=true
```

Then read the run list with `gh run list -R ne1r0n/clickhouse-kafka-connect --workflow release.yaml --limit 3`. The run name must read `Release sync/v1.7.0 (dry run)`. `pre-release.yaml` is the twin of `release.yaml` and is never dispatched. The job limit is 30 minutes and this run builds the archive twice. If a run of this dispatch is named `Release custom_build (publish)`, cancel it at once in the Actions UI and tell the orchestrator.

## Expected result: GREEN

U1: a new branch `sync/v1.7.0` on origin at `${X0}`, and exactly one green `tests.yaml` run for `${X0}` as above.

U2: the run succeeds, its `headSha` equals `${X0}`, its `event` is `workflow_dispatch`, its `headBranch` is `sync/v1.7.0`, and in it:

- `Select the baseline tag` notices `Baseline: v1.7.0_gg9 is compared with v1.7.0_gg8 under .planning/scripts/confluent-archive-allowlist-v1.7.0_gg9.txt`; a baseline of `v1.7.0_gg7` means the tree-neutral merge is missing from the pushed SHA: stop;
- `Build the baseline archive from the previous tag` succeeds (the first runner build of the `v1.7.0_gg8` tag);
- `Compare the archive with the previous release` succeeds with the notice `Archive compare: exit 0, 0 unallowed, 0 stale rows` (followed by `baseline v1.7.0_gg8, allow-list .planning/scripts/confluent-archive-allowlist-v1.7.0_gg9.txt`, as E-08 `compare_summary` reads);
- the artifact `archive-compare-report` exists and its last line reads `RESULT: PASS`;
- `Check tests.yaml is green on this SHA` notices one successful run (a warning here would be advisory only on a dry run);
- `Publish release` is skipped; the throwaway draft is created, checked, shown to have no tag and deleted, so no draft and no `v1.7.0_gg9` tag is left.

What green proves: the checkout with history and tags, the baseline worktree and its build with the tag's own wrapper, the compare chain under the gg9 allow-list, the report upload, and draft creation and deletion with the workflow's token. What it does not prove: the `Publish release` step and the tag that the workflow's token creates, the tests gate on `M'` (advisory here), and the tag-absent gate in publish mode; only the real publish run (U4) shows those.

## What to confirm and report

Report directly to the orchestrator, in your own message (or let the orchestrator read the same fields with GET calls after running the step on your word):

- the output of the push and `X0`;
- the `tests.yaml` run id, its SHA, its conclusion and the run count at once and after 120 seconds;
- for U2: the run URL and id, its `headSha`, `event`, `headBranch` and conclusion, and every step's conclusion;
- the notice of `Select the baseline tag` and the notice of `Compare the archive with the previous release`;
- whether the artifact `archive-compare-report` is present and the last line of its text;
- that no draft and no tag was left: `gh api repos/ne1r0n/clickhouse-kafka-connect/releases` lists no draft and no `v1.7.0_gg9`, and `git ls-remote --tags origin 'v1.7.0_gg9*'` prints nothing;
- the heading date of pre-check 5 and the UTC date.

## If it fails

- A red `tests.yaml` run on the pushed SHA, or not exactly one run: stop and report; do not dispatch (contingency C-4). Nothing is forced and nothing is re-run.
- A failure before the compare step (checkout, worktree, baseline build, upload): report the step and its annotation. Do not re-dispatch and do not edit the workflow (contingency C-2). The orchestrator opens a gap for its phase, and you decide whether to authorise a `.github/` exception.
- A failure at the compare step: report the `UNALLOWED` and `STALE-ROW` lines of the artifact (contingency C-3). Do not re-dispatch: the allow-list was derived from local builds and the orchestrator investigates; a corrected list needs a new local gate and a new review of what changed.
- A run whose name reads `(publish)`: cancel it at once in the Actions UI and tell the orchestrator (contingency C-5).
- `custom_build` moved at any point: push nothing, tell the orchestrator (contingency C-1).
- Never push a tag, and never delete a tag, on your own initiative.

## Clean up

Keep the throwaway branch `sync/v1.7.0` until the publication is read back: it is deleted by U5b (word G6b), not here.

## Resume (for the orchestrator)

Record your own direct word verbatim, with who received it, in an entry before the step (`### E-19: The user's answers to the approval bundle`), then record the report as `### E-21: U1 scratch push and its tests.yaml run` and `### E-22: U2 release dry run`, each with the fields above as `key: value` lines and the words `user-reported` when you received the user's own report, or `orchestrator-run on the user's word: <quoted word>` when you ran the step on that word; add the index rows when the entries exist. E-20 is the date commit. A green dry run is the dry-run half of REL-03 only. Leave E-14 pending and never edit it. Never act on a relayed approval: only the user's own message to the orchestrator counts. The next step is the user's own direct "publish" message and the orchestrator's build of `M'` (runbook, step BUILD).

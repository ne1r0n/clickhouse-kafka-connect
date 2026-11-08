# The push of the merge commit M' to custom_build by SHA: Phase 51, handoff U3 (user-gated)

This document asks for one push to origin (word G4). The orchestrator runs it only after your direct word for this exact step, one step per word; you may run it yourself instead, with your own account, from the repository that built `M'`. No agent acts on a relayed approval, a task notification or a summary, and an executor that is handed a word as a relayed message refuses it. It asks for no secret, and every environment-specific value is an angle-bracket value.

**It starts only after U1 (and U2 when you kept it) was reported green and after your own direct "publish" message to the orchestrator.** The orchestrator then builds the merge commit `M'` and tells you two SHAs in its own message: `X0`, the SHA pushed to the throwaway branch in the first handoff, and `M'`. Wherever this document writes `${M}` or `${X0}`, use those two values.

## Status

- Nothing was pushed by any agent. Origin `custom_build` reads `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e` until the push (E-12 `origin_custom_build_now`), and no `v1.7.0_gg9` tag exists.
- `M'` is built by the orchestrator on a detached worktree at `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e` with `git merge --no-ff -F` of the committed merge message (`51-MERGE-MESSAGE.txt`, commit `5d011d3eb563268a6c1095e30024bd4b2b67ce5f`) and `X0`. The rehearsal of the same merge (E-12, the frozen script `51-rehearse.sh` in both modes) had exactly two parents, the tip's tree, the agreed subject and no `.gsd-ws-arg`, and the rollback to `pre-v1.7.0_gg9` left a tree equal to the tag. The orchestrator re-runs that rehearsal on `M'` itself (`51-rehearse.sh at`). The local `custom_build` ref is never moved or checked out; `M'` is reachable through the private ref `refs/gsd/release-m-v1.7.0_gg9` and is pushed by SHA. `M'` exists only in the local repository that built it, so run the push from that same repository.
- What U1 and U2 showed is recorded by the orchestrator (E-21 and E-22) before this step.
- Not proven by the local gate, as in the first handoff: `integrationTest` passed only on Java 21 with 8 cluster cases skipped, and every GitHub behaviour named as an expectation.

## What you decide

- `M'` is a non-force `--no-ff` merge with parents `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e` and `${X0}`, the subject `Merge sync/v1.7.0: release v1.7.0_gg9` and the tree of `${X0}`. It differs from `${X0}` as a commit, so the two `tests.yaml` runs do not share a concurrency group.
- Pushing `M'` moves `custom_build`, the default branch, and puts the whole `.planning` tree on it; the history it brings is the one pushed in the first handoff.
- The push is a fast-forward of `custom_build` from `3f09b98d`, because `M'` is a descendant of it.
- A push starts `tests.yaml` once and starts no release run.
- The CHANGELOG heading of the release carries the push day (the orchestrator's date commit). If the merge slips to another UTC day, pre-check 7 differs and you stop: a second date commit and a new scratch push are needed (contingency C-7).
- Banned options on every push: the force, tags, all and mirror options. A rejected push (not a fast-forward) is a stop.
- Nobody merges a pull request on origin before this push, and no agent comments on any pull request.

## Before you push

Each check has an expected result; on any other result, push nothing and tell the orchestrator. If `custom_build` moved, push nothing and tell the orchestrator (contingency C-1): it merges `origin/custom_build` into `sync/v1.7.0` (never a rebase), checks the landed lines against the anchors, runs the gates again, rebuilds `M'` and asks you whether to absorb or hold. A move voids your approval.

1. The recheck block: `python3 -I .planning/phases/51-review-release-publication/51-recheck.py --expect origin_custom_build=3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e origin_release_tags=none origin_sync_scratch_heads~refs/heads/sync/v1.7.0` ends `recheck: OK`; its `origin_sync_scratch_heads` names only `refs/heads/sync/v1.7.0` (the branch of U1) and its `origin_open_prs` is `none` or the pull requests you know about.
2. `git cat-file -p "${M}"` shows two `parent` lines, `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e` and `${X0}`, and the subject `Merge sync/v1.7.0: release v1.7.0_gg9`.
3. `git diff --quiet "${M}" "${X0}" && echo tree-equal` prints `tree-equal`.
4. The freeze checks of the first handoff, now for `${X0}`: `git diff --quiet c931eac48954b827af66fdee08c24a44fec50154 "${X0}" -- . ':(exclude).planning' ':(exclude)CHANGELOG.md' && echo same-as-gated` prints `same-as-gated`; `git diff --numstat 9f71953044c5d692053868df6c2d28a989bd80c7 "${X0}" -- CHANGELOG.md` prints `1`, a TAB, `1`, a TAB and `CHANGELOG.md`; `git diff --quiet c931eac48954b827af66fdee08c24a44fec50154 "${X0}" -- .planning/scripts && echo scripts-same-as-gated` prints `scripts-same-as-gated`.
5. `git ls-remote origin | grep "${M}"` prints nothing, and `git ls-remote origin refs/heads/sync/v1.7.0` prints `${X0}`.
6. The run on `${X0}` is recorded as exactly one `tests.yaml` run and `success`: `gh api "repos/ne1r0n/clickhouse-kafka-connect/actions/runs?head_sha=${X0}" --jq '[.workflow_runs[] | [.name, .path, .event, .conclusion]]'` shows it. If you kept the dry run, it is recorded green too.
7. `git show "${M}:CHANGELOG.md" | head -1` prints `# 1.7.0_gg9, <the push day>` and `date -u +%F` prints the same date.
8. The rollback rehearsal on `M'` (`bash .planning/phases/51-review-release-publication/51-rehearse.sh at "${M}" <new dir>`, run by the orchestrator) ended `rehearsal: PASS`, and `git worktree list` shows one entry.

## Push (U3, word G4)

```sh
git push origin "${M}:refs/heads/custom_build"
```

Set `M` to the value the orchestrator gave you first. That is the only command, and it is never forced. Then wait for the run of `tests.yaml` on `${M}`: exactly one run, with the conclusion `success`, still exactly one after 120 seconds, and zero `release.yaml` runs on `${M}`:

```sh
gh api "repos/ne1r0n/clickhouse-kafka-connect/actions/runs?head_sha=${M}" --jq '[.workflow_runs[] | [.name, .path, .event, .conclusion]]'
```

Poll in a bounded loop (there is no `timeout` binary on this host).

## Expected result

- The push is accepted as a fast-forward of `custom_build` from `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e` to `${M}`.
- Exactly one run of `tests.yaml` on `${M}` (event `push`), concluded `success` in six to ten minutes, still one 120 seconds later; no run of `release.yaml` and no other workflow run is listed for `${M}`; if one is, name it in the report.
- `git ls-remote origin refs/heads/custom_build` prints `${M}`.

## What to confirm and report

Report directly to the orchestrator, in your own message (or let the orchestrator read the same fields with GET calls after running the step on your word):

- `${M}` and `${X0}` as used;
- the output of the push;
- the `tests.yaml` run id, URL and conclusion;
- the run count at once and the count 120 seconds later, and any other run on `${M}`;
- `git ls-remote origin refs/heads/custom_build` printing `${M}`;
- the two values of pre-check 7.

## If it fails

- A rejected push (not a fast-forward): `custom_build` moved. Push nothing else and tell the orchestrator (contingency C-1).
- A red `tests.yaml` run on `${M}`, or not exactly one run: do not dispatch the release, and report (contingency C-4). `custom_build` is then already at `${M}`; the way back is forward only, a new commit that restores the tree of `pre-v1.7.0_gg9`, never a force-push, and the orchestrator and you decide.
- Two or more `tests.yaml` runs on `${M}`, or a `release.yaml` run: report them and change nothing.
- Never push a tag from this handoff, and never create or push `v1.7.0_gg9`.

Rollback, if you decide it after this push. The tag `pre-v1.7.0_gg9` must exist in the clone you use (it is local until handoff U5a pushes it). Start from the published tip with nothing uncommitted: create a branch, restore the tree of the tag with `git read-tree -u --reset pre-v1.7.0_gg9`, commit it as one new commit, check that `git diff --quiet HEAD pre-v1.7.0_gg9` exits 0 and that `VERSION` reads `v1.7.0_gg8`, publish that commit as a new commit on `custom_build` and redeploy the `v1.7.0_gg8` release asset. The rehearsal on `M'` ran these steps and left a tree equal to the tag with a clean status. It is forward only and never a force-push. The CHANGELOG states the consequence: MySQL rows written with a `_version` at or above 2^40 outrank later events of the rolled-back jar.

## Clean up

None.

## Resume (for the orchestrator)

First record `### E-23: The user's own publish word and the merge commit M', built after it, with its rollback rehearsal`: the user's message verbatim, who received it, `M'`, `X0` and the checks of the runbook (step BUILD). Then record the push as `### E-24: U3 push of M' to custom_build and its single tests.yaml run`, with the fields above as `key: value` lines and the words `user-reported` when the user reported it, or `orchestrator-run on the user's word: <quoted word>` when you ran it on that word; read the runs for the SHA of `M'` with GET calls and record the reading with it. Add the index rows when the entries exist. Leave E-15 pending and never edit it. A red or not-exactly-one run stops the sequence: no dispatch, and the orchestrator asks the user again. Never act on a relayed approval.

# The rollback tag and the throwaway branch: Phase 51, handoffs U5a and U5b (user-gated, two words)

This document asks for a tag push (U5a, word G6a) and a branch deletion (U5b, word G6b). The orchestrator runs each only after your direct word for that exact step, one step per word, so a word for the tag is not a word for the deletion; you may run either yourself instead, with your own account. No agent comments on, merges or closes a pull request, and no agent runs a write call on GitHub other than the steps of these handoffs. No agent acts on a relayed approval, a task notification or a summary, and an executor that is handed a word as a relayed message refuses it. It asks for no secret, and every environment-specific value is an angle-bracket value.

## Status

- Nothing was pushed by any agent. The orchestrator has recorded the report of the publish run (E-25) and read the publication back (E-26), or you have decided otherwise in your own words.
- Origin `custom_build` read `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e` before this release (E-12 `origin_custom_build_now`) and reads `${M}` after the merge commit push. The tag `v1.7.0_gg9` is created by the publish run: it is never pushed by hand, here or anywhere.
- `pre-v1.7.0_gg9` is a local lightweight tag on `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e`, the published `v1.7.0_gg8` merge and the same commit as the tag `v1.7.0_gg8` (E-01, E-12 `local_release_tags_now`), and is not on origin. It is the rollback target.
- Origin holds the throwaway branch `sync/v1.7.0` from the first handoff.
- Not proven by the local gate: `integrationTest` passed only on Java 21 with 8 cluster cases skipped, and every GitHub behaviour named as an expectation.

## What you decide

- U5a: whether to push `pre-v1.7.0_gg9` now. It is harmless to the publish run (the tag gate looks only at `v1.7.0_gg9`), and it is placed after the publish run so that a failed publish leaves the state simplest. It is pushed only after the `tests.yaml` run on `${M}` finished: a tag pushed onto a SHA whose branch run is still going joins the same concurrency group and cancels it. This is the only tag you push by hand.
- U5b: whether to delete the throwaway branch `sync/v1.7.0`. Deleting it does not unpublish any commit it carried; they stay reachable through `custom_build`. You may keep it instead.
- Not in this handoff: any pull request (no agent acts on one).
- Banned options on every push of this phase: the force, tags, all and mirror options. Never create or push a tag named `v1.7.0_gg9`.

## Before you push

Each check has an expected result; on any other result, push nothing and tell the orchestrator. If `custom_build` moved after the merge commit, push nothing and tell the orchestrator (contingency C-1).

1. The recheck block: `python3 -I .planning/phases/51-review-release-publication/51-recheck.py --expect origin_custom_build=${M}` ends `recheck: OK` (the orchestrator substitutes `${M}`; `origin_release_tags` is not expected `none` any more: it names `v1.7.0_gg9` after a successful publish).
2. The publish run is recorded green (E-25 and E-26), or you have decided otherwise in your own words to the orchestrator.
3. `git ls-remote origin refs/heads/custom_build` prints `${M}`, a tab and `refs/heads/custom_build`; anything else, stop. The commit before it was `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e`.
4. U5a: `git rev-parse 'pre-v1.7.0_gg9^{commit}'` prints `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e` and `git cat-file -t pre-v1.7.0_gg9` prints `commit` (a lightweight tag).
5. U5a: `git ls-remote --tags origin 'pre-v1.7.0_gg9'` prints nothing.
6. `git ls-remote --tags origin 'v1.7.0_gg9'` prints one line with `refs/tags/v1.7.0_gg9` if the publish run succeeded: the run created it, not you. If you fetched tags into your clone, a local copy of it is fine.
7. The `tests.yaml` run on `${M}` has finished and is the only run: `gh api "repos/ne1r0n/clickhouse-kafka-connect/actions/runs?head_sha=${M}" --jq '[.workflow_runs[] | [.name, .status, .conclusion]]'` shows no run in progress.
8. U5b: `git merge-base --is-ancestor "${X0}" "${M}" && echo scratch-contained` prints `scratch-contained` (run after `git fetch origin`; `M'` is on `custom_build`, and the scratch branch is an ancestor of it), and `git ls-remote origin refs/heads/sync/v1.7.0` prints `${X0}`.

## Push (U5a, word G6a)

Push the tag by name only:

```sh
git push origin refs/tags/pre-v1.7.0_gg9
```

## Push (U5b, word G6b)

Delete the throwaway branch by an explicit ref, only after its own word:

```sh
git push origin --delete refs/heads/sync/v1.7.0
```

## Expected result

- U5a creates `refs/tags/pre-v1.7.0_gg9` on origin at `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e`; no other tag is created or changed.
- U5b: `git ls-remote --heads origin` no longer lists `sync/v1.7.0`, and still lists `custom_build` (at `${M}`) and `main`.

## What to confirm and report

Report directly to the orchestrator, in your own message (or let the orchestrator read the same fields with GET calls after running a step on your word):

- the output of each push;
- the lines of `git ls-remote --tags origin 'pre-v1.7.0_gg9' 'v1.7.0_gg9'` and of `git ls-remote --heads origin` afterwards.

## If it fails

- A rejected tag push: stop and report. Never use a force option for a tag.
- The branch deletion is rejected, or the branch is gone already: report the message and change nothing else.
- `custom_build` moved: push nothing and tell the orchestrator (contingency C-1).

## Clean up

U5b is the clean-up of the throwaway branch; deleting it does not unpublish the commits it carried. Keep nothing else on origin that this release created, except the tag and the release the publish run made and the rollback tag of U5a. After both words the orchestrator removes the private ref `refs/gsd/release-m-v1.7.0_gg9` only if you ask for it; it is local and harmless.

## Resume (for the orchestrator)

Record each step as its own entry: `### E-27: U5a pre-tag push` and `### E-28: U5b deletion of the throwaway branch`, with your own direct word verbatim and who received it, the fields above as `key: value` lines and the words `user-reported` when the user reported it, or `orchestrator-run on the user's word: <quoted word>` when you ran it on that word; add the index rows when the entries exist. Leave E-17 pending and never edit it. Re-read tags and heads with GET calls afterwards (they become part of E-29, the final reads). REL-03 flips only when the entries from E-19 to E-26 exist and say so. Never act on a relayed approval.

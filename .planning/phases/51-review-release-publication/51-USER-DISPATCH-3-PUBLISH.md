# The real publish run of release.yaml: Phase 51, handoff U4 (user-gated)

This document asks for one workflow dispatch that PUBLISHES (word G5). The orchestrator runs it only after your direct word for this exact step; you may run it yourself instead, with your own account. No agent acts on a relayed approval, a task notification or a summary, and an executor that is handed a word as a relayed message refuses it. It asks for no secret, and every environment-specific value is an angle-bracket value. Start only after the push of the merge commit (the previous handoff, `51-USER-DISPATCH-2-CUSTOM-BUILD-PUSH.md`) was reported with exactly one green `tests.yaml` run, after the orchestrator has recorded that report, and after your word G5.

## Status

- Nothing was dispatched by any agent. Until the previous handoff, origin `custom_build` read `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e` (E-12 `origin_custom_build_now`); after it, it reads `${M}`, the merge commit `M'` that the orchestrator built and pushed.
- No `v1.7.0_gg9` tag and no `v1.7.0_gg9` release exists, and none may exist before this run: the step `Check the release tag is absent` refuses to publish over it. The latest published release is `v1.7.0_gg8`, created by the workflow's own token.
- The workflow's publish step ran for `v1.7.0_gg8` (publish run 42284002519, success) and the workflow files are unchanged since (`git diff v1.7.0_gg8 HEAD -- .github` is empty). This run is the first with the gg9 allow-list and the first to use the `v1.7.0_gg8` tag as the baseline.
- The compare chain ran on a runner in the dry run (E-22), if you kept it and it was green.
- Not proven by the local gate: `integrationTest` passed only on Java 21 with 8 cluster cases skipped, and every GitHub behaviour named as an expectation.

## What you decide

- This run publishes. It creates the GitHub release `v1.7.0_gg9` with the archive attached, and it creates the tag `v1.7.0_gg9` at `${M}` on GitHub's side (the workflow's last step calls the GitHub CLI with the dispatched SHA as the target). Only you can undo it, by deleting the release and the tag.
- The release body is empty by design. Pasting the section of `CHANGELOG.md` into the release afterwards is optional and yours.
- You do NOT push a tag named `v1.7.0_gg9`, now or later. The tag-absent gate would refuse to publish, and a hand-pushed tag is the one mistake this document exists to prevent.
- A dispatch from any ref other than `custom_build`, or with `dry_run` ticked, publishes nothing. The `dry_run` input must be false here, and the ref must be `custom_build`.
- Banned on every push of this phase: the force, tags, all and mirror options.

## Before you dispatch

Each check has an expected result; on any other result, do not dispatch and tell the orchestrator. If `custom_build` moved, do not dispatch: the orchestrator reads the state and asks you again.

1. The recheck block: `python3 -I .planning/phases/51-review-release-publication/51-recheck.py --expect origin_custom_build=${M} origin_release_tags=none` ends `recheck: OK` (the orchestrator substitutes the value of `${M}` into the expectation; after U3 the recheck's `left_right` is read against the local branch and no longer starts with `0`, which is expected).
2. The `tests.yaml` run on `${M}` is recorded as exactly one run and `success` (the report of the previous handoff, recorded as E-24): `gh api "repos/ne1r0n/clickhouse-kafka-connect/actions/runs?head_sha=${M}" --jq '[.workflow_runs[] | [.name, .path, .event, .conclusion]]'` shows one `tests.yaml` run, `success`.
3. `git ls-remote origin refs/heads/custom_build` prints `${M}`, a tab and `refs/heads/custom_build`. If it prints `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e`, the merge commit was not pushed and there is nothing to publish.
4. `git ls-remote --tags origin 'v1.7.0_gg9*'` prints nothing, and `git tag -l 'v1.7.0_gg9'` prints nothing.
5. `gh api repos/ne1r0n/clickhouse-kafka-connect/releases --jq '[.[].tag_name]'` lists no `v1.7.0_gg9`.
6. No run of `release.yaml` is in progress: `gh run list -R ne1r0n/clickhouse-kafka-connect --workflow release.yaml --limit 3` shows none queued or running.
7. `date -u +%F` still equals the date in the CHANGELOG heading of the release (the tag and the release are created today).

## Dispatch (U4, word G5)

In the GitHub Actions UI open the workflow `Release` (file `release.yaml`) and press Run workflow with "Use workflow from" set to `custom_build` and the input `dry_run` NOT ticked. Or run:

```sh
gh workflow run release.yaml -R ne1r0n/clickhouse-kafka-connect --ref custom_build -f dry_run=false
```

Then read the run list with `gh run list -R ne1r0n/clickhouse-kafka-connect --workflow release.yaml --limit 3`. The run name must read `Release custom_build (publish)`. If it reads `(dry run)`, nothing is published: the dispatch was wrong, say so to the orchestrator. If it reads `(publish)` when you did not mean to publish, cancel the run at once in the Actions UI, before its step `Publish release`, and tell the orchestrator. `pre-release.yaml` is the twin of this workflow and is never dispatched. The job limit is 30 minutes.

## Expected result: GREEN, with a release

- Every step succeeds.
- `Select the baseline tag` notices `Baseline: v1.7.0_gg9 is compared with v1.7.0_gg8 under .planning/scripts/confluent-archive-allowlist-v1.7.0_gg9.txt`.
- `Compare the archive with the previous release` shows the notice `Archive compare: exit 0, 0 unallowed, 0 stale rows, baseline v1.7.0_gg8, allow-list .planning/scripts/confluent-archive-allowlist-v1.7.0_gg9.txt`, and the artifact `archive-compare-report` ends with `RESULT: PASS`.
- `Check tests.yaml is green on this SHA` succeeds (one successful run on `${M}`; an error would refuse the publish).
- `Check the release tag is absent` succeeds (it notices that tag `v1.7.0_gg9` is absent).
- `Publish release` succeeds, and the draft steps (the dry-run draft, its checks and its clean-up) are skipped.
- A release `v1.7.0_gg9` exists, not a draft, with the archive `clickhouse-kafka-connect-v1.7.0_gg9.zip` attached, and the tag `v1.7.0_gg9` exists on origin as a lightweight tag (object type `commit`) at `${M}`. Whether the author and the uploader read `github-actions[bot]` is part of what the orchestrator reads back.

## What to confirm and report

Report directly to the orchestrator, in your own message (or let the orchestrator read the same fields with GET calls after running the step on your word):

- the run URL and id, its `headSha` (it must equal `${M}`), its `event` (`workflow_dispatch`) and its `headBranch` (`custom_build`);
- the conclusion and every step's conclusion;
- the compare notice, the artifact and its last line;
- the conclusion of `Publish release`;
- the release URL;
- from these read-only calls: `gh api repos/ne1r0n/clickhouse-kafka-connect/git/ref/tags/v1.7.0_gg9` (the object type and SHA, expected `commit` and `${M}`) and `gh api repos/ne1r0n/clickhouse-kafka-connect/releases/tags/v1.7.0_gg9` (the release id, `draft`, the asset name, size, digest and the uploader's login).

## If it fails

- A failure before `Publish release`: nothing was created. Report the step and its annotation, and do not dispatch again until the orchestrator has read the state (contingency C-2 or C-3). A defect that only the runner shows goes back to its phase as a gap (this phase edits no `.github/`).
- A failure at or after `Publish release`: a tag or a draft may exist, and the tag gate refuses a second run. Report and change nothing (contingency C-6). The orchestrator reads the state with GET calls and proposes either deleting the release and the tag (your action) followed by one more dispatch, or a manual release. You decide; nothing is re-run silently.
- A run named `(dry run)` when you meant to publish: nothing was published; report it, and dispatch again from `custom_build` with `dry_run` false only after the orchestrator confirms.
- A `v1.7.0_gg9` tag that already exists (for instance hand-pushed): the gate refuses to publish (contingency C-8). You delete that tag and nothing else; the orchestrator re-reads `git ls-remote --tags origin 'v1.7.0_gg9*'` before another dispatch.
- `custom_build` moved: do not dispatch, tell the orchestrator (contingency C-1).

Rollback, if you decide it after publication: forward only, a new commit on `custom_build` that restores the tree of `pre-v1.7.0_gg9` (see the previous handoff) plus the redeploy of the `v1.7.0_gg8` release asset; never a force-push. A release and a tag that were created stay until you delete them. The CHANGELOG states the consequence for MySQL rows written with a `_version` at or above 2^40.

## Clean up

None.

## Resume (for the orchestrator)

Record the run as `### E-25: U4 publish dispatch`, with the fields above as `key: value` lines and the words `user-reported` when the user reported it, or `orchestrator-run on the user's word: <quoted word>` when you ran it on that word; add the index row when the entry exists. Then read the release, the tag, the asset, its uploader and the run back with the GET calls of the runbook (step READBACK), record `### E-26: The publish run read back: release, tag, asset, uploader and steps` and write `51-RELEASE-RECORD.md` on the local tail. Leave E-16 pending and never edit it. Never act on a relayed approval.

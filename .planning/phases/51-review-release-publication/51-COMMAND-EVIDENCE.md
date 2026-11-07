# Phase 51: Command evidence

- **Base commit:** `local_head` = `4814edbe52462b1c6e39268019f5b51a2ea05f58` (HEAD when plan 51-01 started, branch `sync/v1.7.0`); the merge-in commit of E-01 is `74ab0caa4c99ac603607f91bb2395ba2361d23fd`, whose tree equals that of `local_head`.
- **Shell:** macOS zsh, multi-line logic under `/bin/bash` or `python3 -I`. Gradle is run as `env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain ...`; ClickHouse-backed runs prefix `CLICKHOUSE_VERSION=latest CLIENT_VERSION=V2`.
- **Docker:** colima profile `vz`.
- **Date (UTC):** 2026-11-07.
- **Entry format:** each entry has a `### E-NN: {title}` heading, a `Backs:` line, an `sh` fence with the commands as run, a `text` fence of `key: value` lines (keys match `[a-z0-9_]+`, one fact per line, no key twice) with free text allowed after the fence, a UTC timestamp line, and a final line `Verdict: pass`, `Verdict: fail`, `Verdict: pending ({reason})` or `Verdict: unmeasured ({reason})`.
- **Rule:** a fail or pending verdict is fixed by re-measuring in a new entry, never by editing the evidence. Every expected number is labelled measured or derived in the plan and is re-measured here; a measured value that differs is recorded and used, never forced.
- **Helpers (read-only, never edited by an executor):** `51-evidence-check.py` (`7123d354f51d45e019837f43b3a30fbc`), `51-testcase-status.py` (`41f14e07ae7b402ad2e29bfc381a2aff`), `51-allowlist-check.py` (`886006e1302ff7f9b0c2ac023639a38d`), `51-hygiene-check.py` (`8d18a641065b320e28e571a19679ab98`), `51-doc-check.py` (`110fd44a2495ebd4b9845675a0419ad7`), `51-path-check.py` (`641402547d365dc5b663d6c88d6e1604`), `51-id-scan.py` (`0922b7a9ab304cb8a77f181798827ed6`), `51-review-check.py` (`3d18d3cf118e01d2ea045edbff917e53`), `51-changelog-check.py` (`2705879f49b2f9d0e62c769b26757f67`), `51-fd-recount.py` (`74dec3a338826411f129e87ba185c05d`), `51-recheck.py` (`1a1c26d4e1751887ed1325abb37461da`) and `51-rehearse.sh` (`58b12797a9de2561418626bf51ff6ae6`).
- **Evidence ids:** plans make E-01 to E-18; E-14 to E-17 stay pending by design, and the orchestrator records the tail from E-19.
- **Commit authorization:** the user, asked directly by the orchestrator on 2026-11-07 "Do I have your go-ahead for these [about 20 local commits on sync/v1.7.0], as in Phase 50?", answered "Yes, commit locally (Recommended)". This is the authorization for this phase's local commits, as reported to the executor in its prompt by the orchestrator, who received the answer; Phase 50's evidence line is not the authorization.
- **No push happens in plans 51-01 to 51-04.** Reads use `git fetch origin`, `git ls-remote` and `gh api` GET only.

## Index

| Entry | Requirement | Plan | Verdict |
|-------|-------------|------|---------|
| E-01 | REL-03 | 51-01 | pass |
| E-02 | REL-01 | 51-01 | pass |
| E-03 | REL-01 | 51-01 | pending (plan 51-01) |
| E-04 | REL-01 | 51-01 | pending (plan 51-01) |
| E-05 | REV-01 | 51-02 | pending (plan 51-02) |
| E-06 | REV-01 | 51-02 | pending (plan 51-02) |
| E-07 | REV-01 | 51-02 | pending (plan 51-02) |
| E-08 | REL-02 | 51-03 | pending (plan 51-03) |
| E-09 | REL-02 | 51-03 | pending (plan 51-03) |
| E-10 | REL-02 | 51-03 | pending (plan 51-03) |
| E-11 | REL-02 | 51-03 | pending (plan 51-03) |
| E-12 | REL-03 | 51-04 | pending (plan 51-04) |
| E-13 | REL-03 | 51-04 | pending (plan 51-04) |
| E-14 | REL-03 | 51-04 | pending (plan 51-04) |
| E-15 | REL-03 | 51-04 | pending (plan 51-04) |
| E-16 | REL-03 | 51-04 | pending (plan 51-04) |
| E-17 | REL-03 | 51-04 | pending (plan 51-04) |
| E-18 | REL-01 to REL-03, REV-01 | 51-04 | pending (plan 51-04) |

### E-01: Pre-flight, the merge-in of the gg8 release merge, the local tag pre-v1.7.0_gg9 and the tail gate on the merge

Backs: REL-03, ROADMAP Phase 51 criterion 1 (`origin/custom_build` merged into `sync/v1.7.0` by a merge commit, left count 0 afterwards, the anchors invariant passing on the merged tip, the one commit that came in named), U-1, U-4.

```sh
git rev-parse --abbrev-ref HEAD
git rev-parse HEAD
git status --porcelain
python3 -I -c '<md5 of the twelve helpers>' .planning/phases/51-review-release-publication
git ls-files --error-unmatch <the twelve helpers>
bash .planning/milestones/v1.7.0_gg6-maintenance-phases/38-release-publication/38-assets/hygiene-selftest.sh.txt .planning/phases/51-review-release-publication/51-hygiene-check.py /tmp/gsd51/exec/hyg-selftest-1
colima list
python3 --version
git --version
cat VERSION
python3 -I .planning/phases/51-review-release-publication/51-evidence-check.py anchors .planning/scripts/fork-anchors.txt --rows 225
git diff --quiet bffaf2ad62fd7609959d786db64bf5ad557ed41d HEAD -- . ':(exclude).planning'
python3 -I .planning/phases/51-review-release-publication/51-recheck.py > /tmp/gsd51/exec/recheck-before.txt
git rev-list origin/custom_build --not HEAD
git rev-list --left-right --count origin/custom_build...sync/v1.7.0
gh api repos/ClickHouse/clickhouse-kafka-connect/issues/870 --jq '"\(.state) \(.comments)"'
docker run --rm --entrypoint clickhouse clickhouse/clickhouse-server:latest local --query 'SELECT version()'
docker image inspect --format '{{index .RepoDigests 0}}' clickhouse/clickhouse-server:latest
sysctl vm.swapusage
git tag --merged HEAD --list 'v*' | python3 -I .github/scripts/baseline_tag.py v1.7.0_gg9
git fetch origin
git rev-parse origin/custom_build
git merge-tree --write-tree 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e HEAD
git --attr-source="$(git hash-object -t tree /dev/null)" merge --no-ff -F /tmp/gsd51/exec/msg-merge.txt 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e
git rev-list --parents -n 1 HEAD
git diff --quiet HEAD^1 HEAD
git merge-base --is-ancestor origin/custom_build sync/v1.7.0
git rev-list --left-right --count origin/custom_build...sync/v1.7.0
git tag pre-v1.7.0_gg9 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e
git rev-parse 'pre-v1.7.0_gg9^{commit}'
git cat-file -t pre-v1.7.0_gg9
git ls-remote --tags origin 'pre-v1.7.0_gg9*'
git tag --merged HEAD --list 'v*' | python3 -I .github/scripts/baseline_tag.py v1.7.0_gg9
/bin/bash -c 'PRE_TAG=pre-v1.7.0_gg8 UPSTREAM_REF=83808df9a0993cf49b2ceaa4633c782e550c0180 CONFLICTED_PATHS_FILE=.planning/scripts/conflicted-paths-v1.7.0-tail-3.txt bash .planning/scripts/verify-merge-invariants.sh 12e2cf17cca9f5b17917dd9aceaa38b44f3f8b10 74ab0caa4c99ac603607f91bb2395ba2361d23fd > /tmp/gsd51/exec/tail-gate-merge.log 2>&1; echo "tg_exit=$?" >> /tmp/gsd51/exec/tail-gate-merge.log'
```

```text
branch: sync/v1.7.0
local_head: 4814edbe52462b1c6e39268019f5b51a2ea05f58
dirty_paths: M .planning/state.json
helpers_md5: ok
helpers_tracked: yes
hygiene_selftest: selftest_default_hits=7 selftest_strict_hits=9
colima_vz: Running
python_version: 3.14.8
git_version: 2.50.1 (Apple Git-155)
commit_authorization: the user's answer "Yes, commit locally (Recommended)" given on 2026-11-07 to the orchestrator, to its question whether it had the go-ahead for about 20 local commits on sync/v1.7.0 as in Phase 50; no push; no history rewrite
version_file: v1.7.0_gg8
anchors_version_row: VERSION|v1.7.0_gg8|1|BLD-07
anchors_mirror: rows=225 bad=0
tree_equals_phase50_gate: yes
changelog_tail_equals_gg8: yes
origin_custom_build: 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e
origin_tracking_equal: yes
left_right_before: 1 56
left_count_before: 1
left_commit_before: 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e
unpublished_before: 56
origin_heads: 3f09b98d refs/heads/custom_build; bec167d8 refs/heads/main
origin_sync_scratch_heads: none
origin_release_tags: none
local_release_tags: none
origin_open_prs: none
upstream_main: 83808df9a0993cf49b2ceaa4633c782e550c0180
upstream_newest_tag: v1.7.0
upstream_pr_861: open merged=false b62e0ae4
upstream_pr_855: open merged=false ddabf28b
upstream_pr_854: open merged=false 69d1efc5
upstream_pr_788: closed merged=false bb4b4140
upstream_prs_unchanged: yes
upstream_issue_870: open 0
clickhouse_version: 26.10.3.7
clickhouse_digest: clickhouse/clickhouse-server@sha256:739e099abd1157390960a59e4532d21781d8fde57e6e4151cb920ea02c30b1ce
digest_matches_phase50: yes
swap_used: 31692.94M of 32768.00M
baseline_before_merge: v1.7.0_gg7
origin_after_fetch: 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e
merge_tree_probe: yes
merge_commit: 74ab0caa4c99ac603607f91bb2395ba2361d23fd
merge_parents: 4814edbe52462b1c6e39268019f5b51a2ea05f58 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e
merge_tree_equal_first_parent: yes
merge_status_after: M .planning/state.json
is_ancestor: yes
left_right_after: 0 57
left_count_after: 0
origin_ahead_none: yes
commits_that_came_in: 3f09b98d (Merge sync/v1.7.0: release v1.7.0_gg8; it changes no file)
pre_tag_target: 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e
pre_tag_type: commit
pre_tag_on_origin: absent
release_tag_local: none
baseline_after_merge: v1.7.0_gg8
tail_gate_merge_end: 74ab0caa4c99ac603607f91bb2395ba2361d23fd
tail_gate_merge_line: invariants: provenance_paths=11 anchor_commits=341 anchor_rows=225 marker_commits=359 anchor_exempt=0 result=PASS
tail_gate_merge_exit: 0
```

The merge brings in exactly one commit and changes no file: the first line of `git merge-tree --write-tree` equals the tree of the pre-merge head (`5ae0c4aadee97728496cf561418b3ec8ebe94619`), so the merge is tree-neutral. The merge makes the tag `v1.7.0_gg8` an ancestor, so the baseline pipe for `v1.7.0_gg9` moved from `v1.7.0_gg7` to `v1.7.0_gg8`. The left count read 1 before the merge and 0 after it; the right number grows with every planning commit. The tail gate kept `PRE_TAG=pre-v1.7.0_gg8` (the old merge `12e2cf17` requires an ancestor of its first parent, which `pre-v1.7.0_gg9` is not) and ran alone; its commit counts grow with every phase commit, and the two expectations, `anchor_rows=225` and `result=PASS`, held. The local tag `pre-v1.7.0_gg9` was created after the merge and is not pushed. The upstream issue #870 is still open with no comment, so a later upstream fix cannot yet conflict with the fork's change.

Recorded 2026-11-07T21:29:00Z.

Verdict: pass

### E-02: Tracer: VERSION bumped through the script with its anchors row; the generated constant, the baseline tag, the anchors mirror and the guards agree

Backs: REL-01, ROADMAP Phase 51 criterion 2 (`VERSION` reads `v1.7.0_gg9` through `bump_version.py` with its anchors row in the same commit, the generated version agrees after `clean`), T-51-03, T-51-04.

```sh
mkdir -p /tmp/gsd51/w/bump && cp VERSION /tmp/gsd51/w/bump/VERSION && cp .planning/scripts/fork-anchors.txt /tmp/gsd51/w/bump/fork-anchors.txt
python3 -I .github/scripts/bump_version.py gg --version-file /tmp/gsd51/w/bump/VERSION --anchors-file /tmp/gsd51/w/bump/fork-anchors.txt
git diff --no-index --numstat VERSION /tmp/gsd51/w/bump/VERSION
git diff --no-index --numstat .planning/scripts/fork-anchors.txt /tmp/gsd51/w/bump/fork-anchors.txt
python3 -I .github/scripts/bump_version.py gg
git diff --name-only HEAD
git diff --numstat HEAD -- VERSION .planning/scripts/fork-anchors.txt
python3 -I .planning/phases/51-review-release-publication/51-evidence-check.py anchors .planning/scripts/fork-anchors.txt --rows 225
env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --stop
env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain clean generateVersionFile > /tmp/gsd51/exec/version-clean.log 2>&1
grep ARTIFACT_VERSION build/generated/sources/version/java/main/com/clickhouse/kafka/connect/sink/Version.java
rm -rf build/test-results/testUnit
DOCKER_HOST=unix:///nonexistent.sock env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain testUnit --rerun --tests '*BumpVersionScriptUnitTest' --tests '*BaselineTagScriptUnitTest' --tests '*MBeanNameUnitTest' --tests '*ClientEndpointAndOptionsPinUnitTest' > /tmp/gsd51/exec/bump-guards.log 2>&1
python3 -I .planning/phases/51-review-release-publication/51-evidence-check.py failed build/test-results/testUnit
python3 -I .planning/phases/51-review-release-publication/51-evidence-check.py junit build/test-results/testUnit --class .BumpVersionScriptUnitTest
git add VERSION .planning/scripts/fork-anchors.txt && git commit -F /tmp/gsd51/exec/msg-bump.txt
git tag --merged HEAD --list 'v*' | python3 -I .github/scripts/baseline_tag.py "$(tr -d '[:space:]' < VERSION)"
git diff --quiet 4814edbe52462b1c6e39268019f5b51a2ea05f58 HEAD -- src build.gradle.kts settings.gradle.kts gradle .github README.md LICENSE config
git ls-remote --tags origin 'v1.7.0_gg9*' 'pre-v1.7.0_gg9*'
```

```text
scratch_bump_stdout: v1.7.0_gg9
scratch_bump_numstat: 1/1; 1/1
bump_stdout: v1.7.0_gg9
bump_version_file: v1.7.0_gg9
bump_changed_files: .planning/scripts/fork-anchors.txt; VERSION
bump_numstat: 1/1; 1/1
version_rows_in_anchors: 1
anchors_mirror_after: rows=225 bad=0
version_clean_exit: 0
generated_version_line: public static final String ARTIFACT_VERSION = "v1.7.0_gg9";
bump_guard_exit: 0
bump_guard_failed: OK failed: 0 failing testcases, 0 expected
bump_xml: OK junit build/test-results/testUnit class *.BumpVersionScriptUnitTest: tests=52 failures=0 errors=0 skipped=0 files=1
baseline_xml: OK junit build/test-results/testUnit class *.BaselineTagScriptUnitTest: tests=19 failures=0 errors=0 skipped=0 files=1
mbean_xml: OK junit build/test-results/testUnit class *.MBeanNameUnitTest: tests=11 failures=0 errors=0 skipped=0 files=1
endpoint_xml: OK junit build/test-results/testUnit class *.ClientEndpointAndOptionsPinUnitTest: tests=5 failures=0 errors=0 skipped=0 files=1
bump_commit: e286ee171f0b4906797783495c4ee6060da38793
bump_commit_files: .planning/scripts/fork-anchors.txt; VERSION
baseline_after_bump: v1.7.0_gg8
allowlist_gg9_present: no
release_tag_absent: yes
src_unchanged: yes
hygiene_scan: clean
```

The bump rewrites the pattern text of the one existing `VERSION` row of the anchors file and adds no row, so the row count stays 225. The uncommitted changes of the real bump were exactly the two files (the dirty planning state file is excluded from `bump_changed_files`, as the plan states). No JVM crash file appeared and each Gradle run finished on its first attempt. The four guard classes ran 87 tests in total with Docker unreachable, all green. `MBeanNameUnitTest` and `ClientEndpointAndOptionsPinUnitTest` do not read the version constant, so the release identity in the JMX name and the client name is checked by the generated constant, not pinned by a test.

Recorded 2026-11-07T21:31:00Z.

Verdict: pass

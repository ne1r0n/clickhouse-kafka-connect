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
| E-03 | REL-01 | 51-01 | pass |
| E-04 | REL-01 | 51-01 | pass |
| E-05 | REV-01 | 51-02 | pass |
| E-06 | REV-01 | 51-02 | pass |
| E-07 | REV-01 | 51-02 | pass |
| E-08 | REL-02 | 51-03 | pass |
| E-09 | REL-02 | 51-03 | pass |
| E-10 | REL-02 | 51-03 | pass |
| E-11 | REL-02 | 51-03 | pass |
| E-12 | REL-03 | 51-04 | pass |
| E-13 | REL-03 | 51-04 | pass |
| E-14 | REL-03 | 51-04 | pending (plan 51-04) |
| E-15 | REL-03 | 51-04 | pending (plan 51-04) |
| E-16 | REL-03 | 51-04 | pending (plan 51-04) |
| E-17 | REL-03 | 51-04 | pending (plan 51-04) |
| E-18 | REL-01 to REL-03, REV-01 | 51-04 | pass |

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

### E-03: The 1.7.0_gg9 CHANGELOG section audited against its pins under the Unreleased heading, released sections untouched

Backs: REL-01 (no bullet claims more than its pin proves), U-2, PL-6, T-51-05.

```sh
git show 4814edbe52462b1c6e39268019f5b51a2ea05f58:CHANGELOG.md > /tmp/gsd51/exec/changelog-old.md
git show v1.7.0_gg8:CHANGELOG.md > /tmp/gsd51/exec/changelog-gg8.md
grep -c -E 'ARTIFACT_VERSION|CONNECT_CLIENT_NAME' src/test/java/com/clickhouse/kafka/connect/sink/MBeanNameUnitTest.java src/test/java/com/clickhouse/kafka/connect/sink/db/helper/ClientEndpointAndOptionsPinUnitTest.java
python3 -I .planning/phases/51-review-release-publication/51-changelog-check.py check CHANGELOG.md /tmp/gsd51/exec/changelog-gg8.md --heading unreleased --require 'close(partitions)' 'clickhouseClientInsertTimeoutMs' '#870' 'Rollback' 'Pinned by'
python3 -I .planning/phases/51-review-release-publication/51-doc-check.py links CHANGELOG.md
git add CHANGELOG.md && git commit -F /tmp/gsd51/exec/msg-cl.txt
python3 -I .planning/phases/51-review-release-publication/51-id-scan.py e9fb369f5ce3b0f51ecbeada60e5f5ebae157170 CHANGELOG.md
git diff -U0 4814edbe52462b1c6e39268019f5b51a2ea05f58 e9fb369f5ce3b0f51ecbeada60e5f5ebae157170 -- CHANGELOG.md   # the added lines go to /tmp/gsd51/exec/changelog-added.txt
python3 -I .planning/phases/51-review-release-publication/51-hygiene-check.py --strict /tmp/gsd51/exec/changelog-added.txt
```

```text
changelog_heading: # 1.7.0_gg9, Unreleased
changelog_check: OK changelog: heading='# 1.7.0_gg9, Unreleased' pinned=DebeziumRecordConvertorTest,ClickHouseSinkTaskStopUnitTest,InsertTimeoutHelpTextPinUnitTest
changelog_tail_identical: yes
id_scan: ids: hits=0
links_ok: yes
audit_claims: 23
audit_pinned: 16
audit_derived: 7
changed_1: the #870 bullet: the closing sentence names what DebeziumRecordConvertorTest pins and says the failover and Rollback statements are not pinned
changed_2: the close(partitions) bullet: the closing sentence says the Known Issues reference is a note on the previous release, not a pinned claim
changed_3: the help-text bullet: the closing sentence excepts the parenthetical default of 0, which no case asserts
identity_pin_grep: 0 0
release_identity_bullet: omitted (0 0; the claim is checked by the generated constant and the archive compare, which are build gates, not a pin)
hygiene_scan_added_lines: clean
secrets_scan: clean
changelog_commit: e9fb369f5ce3b0f51ecbeada60e5f5ebae157170
changelog_commit_files: CHANGELOG.md
```

Claim audit, read from the test sources (the method or display name is the pin; `derived` follows from the code or from the text and no case asserts it):

| # | Bullet | Claim | Pin |
|---|--------|-------|-----|
| 1 | #870 | `_version` is `(binlog file sequence << 40) or source.pos` when `source.file` has a parseable numeric suffix | pinned: `version_mysqlBinlog_rotationGtidOff_isMonotonic`, `version_mysqlBinlog_snapshotToStream_isMonotonic` |
| 2 | #870 | the file sequence must be below 2^24 and the position below 2^40, the largest packed value fits UInt64 | pinned: `version_mysqlBinlog_outOfRange_fallsBack`, `version_mysqlBinlog_maxPackedValue_fitsUInt64` |
| 3 | #870 | `_version` keeps growing across binlog file rotations | pinned: `version_mysqlBinlog_rotationGtidOff_isMonotonic` |
| 4 | #870 | `_version` keeps growing from snapshot events to streamed events | pinned: `version_mysqlBinlog_snapshotToStream_isMonotonic` |
| 5 | #870 | the PostgreSQL `lsn` rule still comes first | pinned: `version_postgresLsn_winsOverBinlogFile` |
| 6 | #870 | a missing, null, unparseable or out-of-range `source.file` falls back to the GTID sequence, then `source.pos`, unchanged | pinned: `version_mysqlBinlog_fileNull_fallsBackToGtidThenPos`, `version_mysqlBinlog_fileFieldAbsent_fallsBackToPos`, `version_mysqlBinlog_unparseableFile_fallsBack`, `version_mysqlBinlog_outOfRange_fallsBack` |
| 7 | #870 | behind those, the chain continues with SQL Server, then 0 | derived: the SQL Server and the 0 rules have their own cases, but no case reaches them through an unusable `source.file` |
| 8 | #870 | before the fix `_version` came from the GTID sequence or `source.pos`, which restarts after every rotation | derived: the previous behaviour and a MySQL fact; the fallback values are pinned, the restart is not |
| 9 | #870 | ordering across a failover to another MySQL server is not covered | derived: a stated limit that follows from the rule; no case asserts it |
| 10 | #870 | Rollback: after a rollback of the jar, later events lose to rows written at or above 2^40 | derived: a consequence of the rule and of how `ReplacingMergeTree` keeps the higher `_version`; no case asserts it |
| 11 | close | `close(partitions)` runs the delivery strategy's `close` in a `finally` | pinned: `proxyRemovalFailureStillClosesTheDeliveryStrategy` |
| 12 | close | a throwing partition removal no longer skips the strategy's `close` | pinned: `proxyRemovalFailureStillClosesTheDeliveryStrategy`, `closeRunsThePartitionRemovalBeforeTheStrategyClose` |
| 13 | close | with the at-least-once and exactly-once buffered strategies the records buffered for the closed partitions are still dropped | pinned: `proxyRemovalFailureStillDropsTheBufferedRecordsOfEachShippedStrategy` |
| 14 | close | the removal's exception still reaches the caller | pinned: `proxyRemovalFailureStillClosesTheDeliveryStrategy` (`assertSame`) |
| 15 | close | the case where both steps throw is not pinned | derived: the bullet states it itself |
| 16 | close | this closes the `close(partitions)` residual of the `1.7.0_gg8` Known Issues | derived: a cross-reference to the previous release's text, not a behaviour |
| 17 | help text | the V2 insert whose batch has been sent while the server keeps sending progress headers is the one with `async=false`, the client default | pinned: `helpTextStatesTheMeasuredBehaviour` (H5) |
| 18 | help text | the text no longer says that ClickHouse drops duplicates | pinned: `helpTextNoLongerCarriesARetiredClaim` |
| 19 | help text | the retry reuses `insert_deduplication_token` in every mode except `exactlyOnce=false` with `ignorePartitionsWhenBatching=true`, which sends no token | pinned: `helpTextStatesTheMeasuredBehaviour` (H18) |
| 20 | help text | a retried batch is dropped only when the table keeps a deduplication log: a `ReplicatedMergeTree` table within its window | pinned: `helpTextStatesTheMeasuredBehaviour` (H19) |
| 21 | help text | or a `MergeTree` table with `non_replicated_deduplication_window` above 0 | pinned: `helpTextStatesTheMeasuredBehaviour` (H19) |
| 22 | help text | the default of that window is 0 | derived: no required phrase covers the parenthetical default |
| 23 | help text | a `MergeTree` table without a window stores the retried batch a second time; the type, default and validator of the setting are unchanged | pinned: `helpTextStatesTheMeasuredBehaviour` (H20), `onlyTheDocumentationOfTheKeyChanged` |

The #870 closing sentence names the fallback to the GTID sequence and to `source.pos` rather than "the previous rules", because the SQL Server and 0 steps of the chain are not pinned behind an unusable file (claim 7). The help-text pins check the text of the setting; the live behaviour of the ClickHouse side is evidenced by `DedupTokenRetryLiveTest` and is not asserted by the pin class. Neither `MBeanNameUnitTest` nor `ClientEndpointAndOptionsPinUnitTest` reads the version constant, so no release-identity bullet was added. The section names no planning identifier and states no fact about the release object; the heading keeps `Unreleased` until the orchestrator's one-line date commit before the first push.

Recorded 2026-11-07T21:31:54Z.

Verdict: pass

### E-04: docs/FORK-DELTA.md final for gg9: row 75, the recount, the after-gg9 numbers and paragraph, the gate totals and the release paragraph

Backs: REL-01 (FORK-DELTA final with the numbers measured once, PL-4, PL-11), U-2, T-51-05.

```sh
git diff --quiet bffaf2ad62fd7609959d786db64bf5ad557ed41d HEAD -- src build.gradle.kts gradle .github
git diff --shortstat v1.7.0 HEAD -- src build.gradle.kts gradle .github | python3 -I .planning/phases/51-review-release-publication/51-doc-check.py shortstat
git diff --shortstat v1.7.0 HEAD -- src/main | python3 -I .planning/phases/51-review-release-publication/51-doc-check.py shortstat
git diff --shortstat v1.7.0_gg8 HEAD -- src build.gradle.kts gradle .github
git diff --shortstat v1.7.0_gg8 HEAD -- src/main
git diff --shortstat v1.7.0_gg8 HEAD -- src/test
git diff --shortstat v1.7.0_gg8 HEAD -- gradle build.gradle.kts .github src/testFixtures src/integrationTest
git diff --shortstat v1.7.0_gg8 HEAD -- <each of DebeziumRecordConvertor.java, ClickHouseSinkConfig.java, ClickHouseSinkTask.java>
python3 -I .planning/phases/51-review-release-publication/51-fd-recount.py v1.7.0_gg8 HEAD
git diff --quiet v1.7.0 v1.7.0_gg8 -- <DebeziumRecordConvertor.java>
git diff --quiet v1.7.0 HEAD -- <DebeziumRecordConvertor.java>
python3 -I .planning/phases/51-review-release-publication/51-evidence-check.py get .planning/phases/50-help-text-partition-close-document-fixes/50-COMMAND-EVIDENCE.md E-09 <each gate key>
python3 -I .planning/phases/51-review-release-publication/51-id-scan.py HEAD docs/FORK-DELTA.md
python3 -I .planning/phases/51-review-release-publication/51-path-check.py HEAD docs/FORK-DELTA.md
python3 -I - <<'PY'   # the test-tree basis: the 143 test-tree files upstream added or changed between v1.2.9 and v1.7.0, byte-identical at each tip
git diff --name-only --diff-filter=AM v1.2.9 v1.7.0 -- src/test src/integrationTest src/testFixtures
PY
python3 -I .planning/phases/51-review-release-publication/51-doc-check.py numbers docs/FORK-DELTA.md 'after gg9: `v1.7.0` to `v1.7.0_gg9`' --wider "366 48361 1288" --narrow "44 3656 349"
python3 -I .planning/phases/51-review-release-publication/51-doc-check.py numbers docs/FORK-DELTA.md 'after gg8: `v1.7.0` to `v1.7.0_gg8`' --wider "364 47983 1260" --narrow "43 3578 333"
python3 -I .planning/phases/51-review-release-publication/51-fd-recount.py --expect identical=29 import_only=14 modified=20 new=10 differ=44 -- HEAD
python3 -I .planning/phases/51-review-release-publication/51-doc-check.py links docs/FORK-DELTA.md CHANGELOG.md
git add docs/FORK-DELTA.md && git commit -F /tmp/gsd51/exec/msg-fd.txt
python3 -I .planning/phases/51-review-release-publication/51-id-scan.py 7830d1549f5e319c3d7152ced42384e6e1d8c210 docs/FORK-DELTA.md
python3 -I .planning/phases/51-review-release-publication/51-path-check.py 7830d1549f5e319c3d7152ced42384e6e1d8c210 docs/FORK-DELTA.md
python3 -I .planning/phases/51-review-release-publication/51-hygiene-check.py --strict /tmp/gsd51/exec/fd-added.txt
```

```text
scope_unchanged_since_phase50: yes
shortstat_wider: 366 48361 1288
shortstat_main: 44 3656 349
shortstat_wider_since_gg8: 6 384 34
shortstat_main_since_gg8: 3 80 18
shortstat_test_since_gg8: 3 304 16
scopes_empty_since_gg8: yes
shortstat_files_since_gg8: DebeziumRecordConvertor 68/11; ClickHouseSinkConfig 4/2; ClickHouseSinkTask 8/5
recount_gg8: present=63 identical=30 import_only=14 modified=19 new=10 deleted=0 differ=43
recount_tip: present=63 identical=29 import_only=14 modified=20 new=10 deleted=0 differ=44
moved_file: DebeziumRecordConvertor
gate_totals_source: 50-COMMAND-EVIDENCE.md E-09 (the Phase 50 gate head, the same sources and tests)
gate_testunit_tests: 2352
gate_testunit_skipped: 2
gate_suite_tests: 2955
gate_suite_skipped: 18
gate_skips: OK skips: named=7 state_mismatch_cases=11 unexpected=0
gate_testunit_total: 2352
gate_suite_total: 2955
anchor_rows: 225
fd_ids_before: ids: hits=660
fd_paths_before: paths: candidates=99 resolved=71 abbreviated=20 abbreviated_unique=20 placeholders=2 by_design=6 unresolved=0
test_tree_row_check: changed: of the 143 test-tree files the row counts, 115 were byte-identical at v1.7.0_gg8 and 114 are at HEAD, because DebeziumRecordConvertorTest now differs; the row reads 114 byte-identical, 29 that differ and lists the file among the last seven
test_tree_moved_file: DebeziumRecordConvertorTest
line5_check: unchanged
fd_numbers_check: OK numbers: label 'after gg9: `v1.7.0` to `v1.7.0_gg9`'
fd_gg8_rows_kept: yes
fd_row75_check: yes
fd_recount_check: yes
fd_totals_check: yes
fd_ids_after: ids: hits=660
fd_paths_after: paths: candidates=99 resolved=71 abbreviated=20 abbreviated_unique=20 placeholders=2 by_design=6 unresolved=0
links_ok: yes
hygiene_scan_added_lines: clean
secrets_scan: clean
scope_after: docs/FORK-DELTA.md
fd_commit: 7830d1549f5e319c3d7152ced42384e6e1d8c210
fd_commit_files: docs/FORK-DELTA.md
```

Every measured value equals its planning value, so nothing was forced. The test-tree row was not on the plan's list of stale places; its basis (the 143 files that upstream added or changed between `v1.2.9` and `v1.7.0` and that still exist at `v1.7.0`) showed one more file that differs from upstream since the gg8 tag, `DebeziumRecordConvertorTest`, so the row was corrected in the same commit (114 byte-identical and 29 that differ, the file listed with the last seven). The `src/main` row, the raw-numbers intro, both tables, the command block, the gg8-to-gg9 paragraph, the recount paragraph, the totals sentence and the gg9 release paragraph carry the gg9 values; the gg9 release paragraph names no date and no SHA of the gg9 merge, only the published merge `3f09b98d` and the tag `pre-v1.7.0_gg9`. The totals sentence uses the Phase 50 gate totals because the sources and tests are unchanged since that gate head; plan 51-03 requires its gates to equal them. Line 5 reads correctly for gg9.

Recorded 2026-11-07T21:34:33Z.

Verdict: pass

### E-05: Review round 1 of the gg9 change set by a fresh gsd-code-reviewer

Backs: REV-01 (an independent fresh-context review of the gg9 change set before any gate or approval), ROADMAP Phase 51 criterion 3.

```sh
git diff --name-only 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e HEAD -- . ':(exclude).planning'
Agent(subagent_type=gsd-code-reviewer, prompt=brief /tmp/gsd51/review/brief-r1.md)   # spawned by the orchestrator
python3 -I .planning/phases/51-review-release-publication/51-review-check.py round .planning/phases/51-review-release-publication/51-REVIEW.md --diff-base 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e --files <eleven files> --tokens <fifteen tokens>
python3 -I .planning/phases/51-review-release-publication/51-review-check.py agents .planning/phases/51-review-release-publication/51-REVIEW.md --expect-ids a5c3f5202b7a95c49
```

```text
reviewer_agent: round 1 agentId=a5c3f5202b7a95c49 (gsd-code-reviewer spawned by the orchestrator with the Agent tool, fresh context)
agents_check: OK agents: rounds=1 distinct=1 ids=a5c3f5202b7a95c49
brief_files: src/main/java/com/clickhouse/kafka/connect/sink/data/convert/DebeziumRecordConvertor.java; src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkConfig.java; src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTask.java; src/test/java/com/clickhouse/kafka/connect/sink/data/convert/DebeziumRecordConvertorTest.java; src/test/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTaskStopUnitTest.java; src/test/java/com/clickhouse/kafka/connect/sink/InsertTimeoutHelpTextPinUnitTest.java; CHANGELOG.md; docs/FORK-DELTA.md; VERSION; .planning/scripts/fork-anchors.txt; docs/ROLLOUT-v1.7.0_gg8.md
brief_path: /tmp/gsd51/review/brief-r1.md
round1_findings: 6
review_commit: 80972b134806dfe175c4f5399157e809d8342900
schema_check: OK round: findings=6 rounds=2
own_checks_before: ok
```

Verdict: pass

### E-06: Review rounds and fixes until a round found nothing

Backs: REV-01 (each finding fixed, rejected or deferred; each fix reviewed by a later fresh reviewer; the rounds ended clean), ROADMAP Phase 51 criterion 3.

```sh
git show a8d91b56 9f719530 --stat
Agent(subagent_type=gsd-code-reviewer, prompt=brief /tmp/gsd51/review/brief-r2.md)   # spawned by the orchestrator
python3 -I .planning/phases/51-review-release-publication/51-review-check.py rounds .planning/phases/51-review-release-publication/51-REVIEW.md --max-rounds 3
python3 -I .planning/phases/51-review-release-publication/51-review-check.py agents .planning/phases/51-review-release-publication/51-REVIEW.md --expect-ids a5c3f5202b7a95c49,a0b94d49fa9e08ae5
python3 -I .planning/phases/51-review-release-publication/51-changelog-check.py check CHANGELOG.md <gg8 copy> --heading unreleased --require <five>
python3 -I .planning/phases/51-review-release-publication/51-id-scan.py HEAD docs/FORK-DELTA.md
python3 -I .planning/phases/51-review-release-publication/51-doc-check.py links CHANGELOG.md docs/FORK-DELTA.md
```

```text
rounds: 2
max_rounds: 3
reviewer_agent: round 2 agentId=a0b94d49fa9e08ae5 (gsd-code-reviewer spawned by the orchestrator with the Agent tool, fresh context)
agents_check: OK agents: rounds=2 distinct=2 ids=a5c3f5202b7a95c49,a0b94d49fa9e08ae5
round_findings: 1:6; 2:0
fix_commits: a8d91b56; 9f719530
fix_WR-02_reproof: the three failing cases (strategy-close, AT_LEAST_ONCE_BUFFERED and EXACTLY_ONCE_BUFFERED rows) match 50-COMMAND-EVIDENCE.md E-05 tests=14 failures=3; the DIRECT row is described as passing either way
fix_WR-03_reproof: QueryIdentifier two-argument constructor is used only at the Processing site for exactlyOnce=false with ignorePartitionsWhenBatching=true; DedupTokenRetryLiveTest redeliveredRangeOnReplicatedTableIsDroppedWithoutExactlyOnce exists
fix_WR-01_reproof: the quoted debeziumCDCEnabled string matches ClickHouseSinkConfig.java line 795
last_round_clean: yes
round3_decision: none
gap_closure_returned: none
own_checks_after_last_fix: ok
rounds_check: OK rounds: [(1, 6), (2, 0)] last_clean=True decision=False max_rounds=3
changelog_check: OK changelog: heading='# 1.7.0_gg9, Unreleased' pinned=DebeziumRecordConvertorTest,ClickHouseSinkTaskStopUnitTest,InsertTimeoutHelpTextPinUnitTest
fd_ids_after_fix: ids: hits=660
links_after_fix: OK links: 33 relative targets checked, 0 broken
user_decision_src_findings: asked directly by the orchestrator on 2026-11-07, answer "Defer all three (Recommended)" for WR-01, IN-01 and IN-02
user_decision_gg8_note: asked directly by the orchestrator on 2026-11-07, answer "Leave the note as published (Recommended)" for WR-04
```

Verdict: pass

### E-07: Every review finding is dispositioned and the release documents are frozen for the allow-list and the gates

Backs: REV-01 (no finding open; documents frozen), the Freeze rule.

```sh
git rev-list 4814edbe52462b1c6e39268019f5b51a2ea05f58..HEAD > /tmp/gsd51/review/phase-commits.txt
python3 -I .planning/phases/51-review-release-publication/51-review-check.py disposition .planning/phases/51-review-release-publication/51-REVIEW.md .planning/phases/51-review-release-publication/51-REVIEW-DISPOSITION.md --commits /tmp/gsd51/review/phase-commits.txt
git diff --name-only 4814edbe52462b1c6e39268019f5b51a2ea05f58 HEAD -- . ':(exclude).planning'
git diff --name-only 4814edbe52462b1c6e39268019f5b51a2ea05f58 HEAD -- .planning/scripts
git log -1 --format=%H -- . ':(exclude).planning'
```

```text
docs_frozen_scope: CHANGELOG.md; VERSION; docs/FORK-DELTA.md
scripts_scope: .planning/scripts/fork-anchors.txt
last_non_planning_commit: 9f71953044c5d692053868df6c2d28a989bd80c7
dispositions: fixed:2 rejected:0 deferred:4
disposition_check: OK disposition: findings=6 rows=6
docs_frozen: yes
pending_verdicts: none
disposition_commit: 0c1e83623942eac6313a5eab9a2fe6796163cfef
```

Verdict: pass

### E-08: The gg9 archive allow-list is generated last from the final tree and the local compare passes in both polarities

Backs: REL-02 (the allow-list `release.yaml` reads for `VERSION` `v1.7.0_gg9`), ROADMAP Phase 51 criterion 4, U-1, G-1, G-2.

```sh
git diff --quiet 0c1e83623942eac6313a5eab9a2fe6796163cfef HEAD -- src build.gradle.kts settings.gradle.kts gradle README.md LICENSE config .github VERSION CHANGELOG.md docs
git tag --merged HEAD --list 'v*' | python3 -I .github/scripts/baseline_tag.py "$(tr -d '[:space:]' < VERSION)"
mkdir /tmp/gsd51/w/final-base-src /tmp/gsd51/w/final-tip-src /tmp/gsd51/w/final-arch
git archive v1.7.0_gg8 | tar -x -C /tmp/gsd51/w/final-base-src
git archive HEAD | tar -x -C /tmp/gsd51/w/final-tip-src
(cd /tmp/gsd51/w/final-base-src && env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain createConfluentArchive)
(cd /tmp/gsd51/w/final-tip-src && env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain createConfluentArchive)
python3 -I .github/scripts/compare_confluent_archives.py final-arch/base.zip final-arch/tip.zip final-arch/empty.txt
python3 -I .github/scripts/compare_confluent_archives.py final-arch/base.zip final-arch/tip.zip .planning/scripts/confluent-archive-allowlist-v1.7.0_gg9.txt
python3 -I 51-allowlist-check.py rows|cover (list, comment-only compare output)
three mutations on copies: a stale row, the Version.class row dropped, a "*.class" row
rm -rf build/test-results/testUnit
DOCKER_HOST=unix:///nonexistent.sock env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain testUnit --rerun --tests '*CompareConfluentArchivesScriptUnitTest' --tests '*ReleaseWorkflowGuardUnitTest' --tests '*AllowListWildcardRuleUnitTest'
git add .planning/scripts/confluent-archive-allowlist-v1.7.0_gg9.txt && git commit -F <message>
```

```text
tip_head: 9e09a2f3aab2134698f1c99160b0f4d8f07a1382
docs_frozen_tip: 0c1e83623942eac6313a5eab9a2fe6796163cfef
archive_inputs_unchanged_since_freeze: yes
baseline_tag: v1.7.0_gg8
workflow_allowlist_path_matches: yes
final_base_verify_line: verifyConfluentArchive: 7935 inner entries, no nested jar, no Kafka API class
final_tip_verify_line: verifyConfluentArchive: 7935 inner entries, no nested jar, no Kafka API class
final_base_entries: 7935
final_tip_entries: 7935
final_tip_bytes: 13573202
final_java: default toolchain, IBM JDK 17 (Semeru, OpenJ9)
empty_compare_exit: 1
empty_compare_totals: totals files-a 7515 files-b 7515 only-a 0 only-b 0 changed 8 same 7507
empty_compare_unallowed: 8
empty_compare_paths: META-INF/MANIFEST.MF; com/clickhouse/kafka/connect/sink/ClickHouseSinkConfig.class; com/clickhouse/kafka/connect/sink/ClickHouseSinkTask.class; com/clickhouse/kafka/connect/sink/Version.class; com/clickhouse/kafka/connect/sink/data/convert/DebeziumRecordConvertor$1.class; com/clickhouse/kafka/connect/sink/data/convert/DebeziumRecordConvertor.class; com/clickhouse/kafka/connect/sink/db/helper/ClickHouseHelperClient.class; com/clickhouse/kafka/connect/util/jmx/SinkTaskStatistics.class
empty_compare_version_changes: none
empty_compare_manifest: MANIFEST.MF: differs only in Implementation-Version
unexpected_differences: none
list_rows: OK rows=8
list_rows_count: 8
list_cover: OK differences=8 covered=8 uncovered=0 overlapping=0 stale_rows=0
wildcard_rows: 0
two_segment_rule: ok
header_line1_ok: yes
list_compare_exit: 0
list_compare_result: RESULT: PASS
compare_summary: exit 0, 0 unallowed, 0 stale rows, baseline v1.7.0_gg8, allow-list .planning/scripts/confluent-archive-allowlist-v1.7.0_gg9.txt
list_compare_manifest: MANIFEST.MF: differs only in Implementation-Version
list_compare_nested_jars: 0
list_compare_kafka_classes: 0
mutation_stale: exit=1 STALE-ROW zz/nothing/*
mutation_deleted: exit=1 UNALLOWED CHANGED com/clickhouse/kafka/connect/sink/Version.class
mutation_wildcard: exit=2 ERROR: a glob must start with a literal path prefix; one that starts with a wildcard (* ? [) is not anchored to a path and is refused
projection_equal: no
projection_difference_note: the research projection held seven paths; the measured set adds com/clickhouse/kafka/connect/sink/data/convert/DebeziumRecordConvertor$1.class, owned by the #870 source change of DebeziumRecordConvertor (the synthetic switch map of its enum switch, which the research did not count; its class bytes differ only in the line number table, javap shows line 150 against line 155, because the source lines moved), so the totals read changed 8 same 7507 instead of changed 7 same 7508; the other seven paths equal the projection
guards_exit: 0
guards_failed: OK failed: 0 failing testcases, 0 expected
compare_xml: OK junit build/test-results/testUnit class *CompareConfluentArchivesScriptUnitTest: tests=58 failures=0 errors=0 skipped=0 files=1
relguard_xml: OK junit build/test-results/testUnit class *ReleaseWorkflowGuardUnitTest: tests=38 failures=0 errors=0 skipped=0 files=1
wildcard_xml: OK junit build/test-results/testUnit class *AllowListWildcardRuleUnitTest: tests=14 failures=0 errors=0 skipped=0 files=1
allowlist_commit: 7138c53ed6aa6f747807712ac2d598c474cf752c
allowlist_commit_files: .planning/scripts/confluent-archive-allowlist-v1.7.0_gg9.txt
generated_last: yes
hygiene_scan: clean
secrets_scan: clean
```

The research projected seven rows and `changed 7`; the measurement is eight (`changed 8`), the one extra being an inner class of a changed connector class, which the gg8 list also carried as an exact row. It has an owner, so it is a recorded finding (G-1), not an unexplained difference. Neither archive is a shipped asset: both were built locally from clean exports, each with its own wrapper, and the runner compare decides at release time.

Recorded 2026-11-07T21:53:30Z.

Verdict: pass

### E-09: Docker-free gates on the gated head: origin, tail gate, clean version, testUnit, scope and numbers

Backs: REL-02 (Docker-free half), ROADMAP Phase 51 criterion 4, G-3, G-5, G-6, PL-9, PL-10, T-51-09, T-51-10, T-51-12.

```sh
git rev-parse HEAD
python3 -I .planning/phases/51-review-release-publication/51-recheck.py
git diff --name-only 4814edbe52462b1c6e39268019f5b51a2ea05f58 c931eac48954b827af66fdee08c24a44fec50154 -- . ':(exclude).planning'
git diff --name-only 4814edbe52462b1c6e39268019f5b51a2ea05f58 c931eac48954b827af66fdee08c24a44fec50154 -- .planning/scripts
./gradlew --stop; sysctl vm.swapusage
PRE_TAG=pre-v1.7.0_gg8 UPSTREAM_REF=83808df9a0993cf49b2ceaa4633c782e550c0180 CONFLICTED_PATHS_FILE=.planning/scripts/conflicted-paths-v1.7.0-tail-3.txt bash .planning/scripts/verify-merge-invariants.sh 12e2cf17cca9f5b17917dd9aceaa38b44f3f8b10 c931eac48954b827af66fdee08c24a44fec50154
env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain clean generateVersionFile
DOCKER_HOST=unix:///nonexistent.sock docker info
rm -rf build/test-results/testUnit
DOCKER_HOST=unix:///nonexistent.sock env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain testUnit --rerun
python3 -I 51-testcase-status.py dump build/test-results/testUnit-snapshot status-gate-testunit.tsv
python3 -I 51-doc-check.py numbers docs/FORK-DELTA.md 'after gg9: ...' --wider <fresh shortstat> --narrow <fresh shortstat>
python3 -I 51-fd-recount.py --expect identical=29 import_only=14 modified=20 new=10 differ=44 -- HEAD
python3 -I 51-id-scan.py HEAD docs/FORK-DELTA.md
```

```text
gated_head: c931eac48954b827af66fdee08c24a44fec50154
dirty_paths: .planning/state.json (the pre-existing modification, never staged)
plan_files_md5_ok: yes
anchors_mirror: rows=225 bad=0
origin_custom_build_now: 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e
left_right_now: 0 75
origin_sync_scratch_heads_now: none
origin_release_tags_now: none
upstream_main_now: 83808df9a0993cf49b2ceaa4633c782e550c0180
upstream_newest_tag_now: v1.7.0
origin_open_prs_now: none
frozen_scope: CHANGELOG.md; VERSION; docs/FORK-DELTA.md
scripts_scope: .planning/scripts/confluent-archive-allowlist-v1.7.0_gg9.txt; .planning/scripts/fork-anchors.txt
docs_unchanged_since_freeze: yes
last_non_planning_commit: 9f71953044c5d692053868df6c2d28a989bd80c7
swap_used: 31653.06M of 32768.00M
tail_gate_line: invariants: provenance_paths=11 anchor_commits=359 anchor_rows=225 marker_commits=377 anchor_exempt=0 result=PASS
tail_gate_exit: 0
tail_gate_range: 12e2cf17..c931eac4
tail_gate_started: 2026-11-07T21:54:09Z
tail_gate_finished: 2026-11-07T22:14:59Z
version_clean_gate_exit: 0
generated_version_line: public static final String ARTIFACT_VERSION = "v1.7.0_gg9";
docker_unreachable: yes
gate_testunit_docker_host: unix:///nonexistent.sock
gate_testunit_exit: 0
gate_testunit_tests: 2352
gate_testunit_failures: 0
gate_testunit_errors: 0
gate_testunit_skipped: 2
gate_testunit_failed: OK failed: 0 failing testcases, 0 expected
tmo_pin_tests: count=32
stop_pin_tests: count=14
debezium_tests: count=37
jvm_crash: none
fd_numbers_check: OK numbers: label 'after gg9: `v1.7.0` to `v1.7.0_gg9`'
fd_recount_check: yes
fd_ids_gate: ids: hits=660
changelog_heading: # 1.7.0_gg9, Unreleased
utc_today: 2026-11-07
```

The tail gate ran once, alone, with no Gradle job beside it (about 21 minutes, swap near 96 percent); `testUnit` ran 107 XML files with Docker proven unreachable and finished in 50 seconds on the default toolchain with no crash file in the repository root. The numbers equal E-04's: the `testUnit` total 2352, the recount and the FORK-DELTA label. The anchors invariant counts grew by the phase's commits (359 anchor commits, 377 marker commits) with `anchor_rows` unchanged at 225.

Recorded 2026-11-07T22:18:00Z.

Verdict: pass

### E-10: One cache-busted full suite on latest x V2 on a pinned image

Backs: REL-02 (live suite), ROADMAP Phase 51 criterion 4, PL-2, PL-9, G-5, T-51-09, T-51-11.

```sh
./gradlew --stop
docker run --rm --entrypoint clickhouse clickhouse/clickhouse-server:latest local --query 'SELECT version()'
docker image inspect --format '{{index .RepoDigests 0}}' clickhouse/clickhouse-server:latest
rm -rf build/test-results/test
CLICKHOUSE_VERSION=latest CLIENT_VERSION=V2 env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain test --rerun
cp -R build/test-results/test /tmp/gsd51/exec/xml-gate-suite
python3 -I 51-testcase-status.py dump /tmp/gsd51/exec/xml-gate-suite /tmp/gsd51/exec/status-gate-suite.tsv
python3 -I 51-evidence-check.py junit|skips|failed /tmp/gsd51/exec/xml-gate-suite
python3 -I 51-testcase-status.py count /tmp/gsd51/exec/status-gate-suite.tsv <class> PASS [--name-contains <text>]
docker run --rm --entrypoint clickhouse clickhouse/clickhouse-server:latest local --query 'SELECT version()'
docker image inspect --format '{{index .RepoDigests 0}}' clickhouse/clickhouse-server:latest
```

```text
clickhouse_version_before: 26.10.3.7
clickhouse_digest_before: clickhouse/clickhouse-server@sha256:739e099abd1157390960a59e4532d21781d8fde57e6e4151cb920ea02c30b1ce
digest_matches_phase50: yes
clickhouse_version_after: 26.10.3.7
clickhouse_digest_after: clickhouse/clickhouse-server@sha256:739e099abd1157390960a59e4532d21781d8fde57e6e4151cb920ea02c30b1ce
digest_stable: yes
gate_suite_exit: 0
gate_suite_tests: 2955
gate_suite_failures: 0
gate_suite_errors: 0
gate_suite_skipped: 18
gate_skips: OK skips: named=7 state_mismatch_cases=11 unexpected=0
gate_suite_failed: OK failed: 0 failing testcases, 0 expected
suite_debezium_pass: count=37
pins_870_a: count=6
pins_870_b: count=8
pins_870_c: count=1
pins_870_sum: 15
stop_pin_pass: count=14
tmo_pin_pass: count=32
clickhouse_version: 26.10.3.7
gate_java: default toolchain (JDK 17; the IBM Semeru OpenJ9 17 installs are the only JDK 17 Gradle detected, and a Semeru worker was seen running)
jvm_crash: none
```

One run, no re-run: Gradle reported `BUILD SUCCESSFUL in 2m 46s` with the `test` task executed (3 executed, 19 up-to-date), 156 XML files, the suite summary `2955 tests, 2937 succeeded, 0 failed, 18 skipped`, and no crash file in the repository root. The total equals E-04's measured suite total, so the bump and the documents added no test. The three #870 name groups sum to exactly the 15 the research counted.

Recorded 2026-11-07T22:20:40Z (the clock reading of the last measurement; the line first read 22:22:30Z, a time the clock had not reached when the entry was committed, and is corrected here in the E-11 commit).

Verdict: pass

### E-11: integrationTest on latest x V2 from the frozen tip and the go decision

Backs: REL-02 (integrationTest), ROADMAP Phase 51 criterion 4, PL-3, G-4, G-7, G-8, T-51-09, T-51-11.

```sh
./gradlew --stop
grep -n 'ARTIFACT_VERSION =' build/generated/sources/version/java/main/com/clickhouse/kafka/connect/sink/Version.java
rm -rf build/test-results/integrationTest
CLICKHOUSE_VERSION=latest CLIENT_VERSION=V2 env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain integrationTest
./gradlew --stop; rm -rf build/test-results/integrationTest
CLICKHOUSE_VERSION=latest CLIENT_VERSION=V2 env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain integrationTest -PjavaVersion=21
cp -R build/test-results/integrationTest /tmp/gsd51/exec/xml-gate-it
python3 -I 51-testcase-status.py dump /tmp/gsd51/exec/xml-gate-it /tmp/gsd51/exec/status-gate-it.tsv
python3 -I 51-evidence-check.py junit|failed /tmp/gsd51/exec/xml-gate-it
```

```text
it_generated_version_line: public static final String ARTIFACT_VERSION = "v1.7.0_gg9";
it_started: 2026-11-07T22:21:03Z
it_attempt1: environment: JVMCFRE199E bad major version 65.0 of class=java/lang/Object, the maximum supported major version is 61.0; offset=6 (default toolchain, BUILD FAILED in 11s, test process could not start)
it_attempts: 2
it_attempt2_started: 2026-11-07T22:21:33Z
it_java: -PjavaVersion=21 (Homebrew OpenJDK 21.0.12.1)
it_exit: 0
it_tests: 64
it_failures: 0
it_errors: 0
it_skipped: 9
it_skipped_classes: com.clickhouse.kafka.connect.sink.ClickHouseCloudTest; com.clickhouse.kafka.connect.sink.ExactlyOnceTest
it_passed_by_class: ClickHouseSinkConnectorIntegrationTest 55 PASS; ExactlyOnceTest 8 SKIP; ClickHouseCloudTest 1 SKIP
it_gradle_summary: Tests summary: 56 tests, 55 succeeded, 0 failed, 1 skipped
it_wall: BUILD SUCCESSFUL in 30m 57s
it_failure_attribution: none
go_decision: go
```

Attempt 1 on the default toolchain (the OpenJ9 17 runtime) failed at once with the gg7 shape: the log shows `JVMCFRE199E bad major version 65.0 of class=java/lang/Object`, the runtime reading at most major version 61, so the test process never ran a case (Gradle: `Test process encountered an unexpected problem`); the cause beyond that log line was not investigated; it is an environment result, not a product failure. Attempt 2 added `-PjavaVersion=21`, ran 30 minutes 57 seconds and ended green: 55 passing cases of `ClickHouseSinkConnectorIntegrationTest`, no failure, no error. The nine skips are assumptions, not failures: `ClickHouseCloudTest` needs the cloud properties (unset), and `ExactlyOnceTest` skips its eight cases in its `@BeforeAll` (`Assumptions.assumeTrue(isCluster || isCloud, ...)`) because this run is a standalone ClickHouse with `CLICKHOUSE_CLUSTER_NAME` unset, so the exactly-once cluster cases did not run here; the research projected 55 tests with one skip and counted neither of those eight. Gradle's own summary line counts the same run as 56 tests; the XML dump (64 cases) is the count used here. The JVM choice for `integrationTest` (default OpenJ9 17 cannot run it, Java 21 can) is a bundle item for the user. Docker held six unrelated containers of the user's throughout; none was touched.

Recorded 2026-11-07T22:53:24Z.

Verdict: pass

### E-12: Publication rehearsal on the gated tip: recheck 3, the merge message, the dry-run merge D and the rollback rehearsal in both modes

Backs: REL-03 (the publication path rehearsed without a push), ROADMAP Phase 51 criterion 5, U-1, U-4, PL-5, PL-12.

```sh
git rev-parse HEAD
git diff --quiet c931eac48954b827af66fdee08c24a44fec50154 7518036abe517e1647f28f820eb3019c9a1e41b9 -- . ':(exclude).planning'
git diff --quiet c931eac48954b827af66fdee08c24a44fec50154 7518036abe517e1647f28f820eb3019c9a1e41b9 -- .planning/scripts
python3 -I .planning/phases/51-review-release-publication/51-recheck.py > /tmp/gsd51/exec/recheck-3.txt
git rev-list --count sync/v1.7.0 --not --remotes=origin
git commit -F <message file> -- .planning/phases/51-review-release-publication/51-MERGE-MESSAGE.txt
bash .planning/phases/51-review-release-publication/51-rehearse.sh merge 7518036abe517e1647f28f820eb3019c9a1e41b9 /tmp/gsd51/w/rehearse-attr .planning/phases/51-review-release-publication/51-MERGE-MESSAGE.txt
MODE=plain bash .planning/phases/51-review-release-publication/51-rehearse.sh merge 7518036abe517e1647f28f820eb3019c9a1e41b9 /tmp/gsd51/w/rehearse-plain .planning/phases/51-review-release-publication/51-MERGE-MESSAGE.txt
git diff -U0 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e HEAD -- CHANGELOG.md docs/FORK-DELTA.md
python3 -I .planning/phases/51-review-release-publication/51-hygiene-check.py --strict .planning/phases/51-review-release-publication/51-MERGE-MESSAGE.txt
docker run --rm --entrypoint clickhouse clickhouse/clickhouse-server:latest local --query 'SELECT version()'
docker image inspect --format '{{index .RepoDigests 0}}' clickhouse/clickhouse-server:latest
```

```text
rehearsed_tip: 7518036abe517e1647f28f820eb3019c9a1e41b9
gated_head: c931eac48954b827af66fdee08c24a44fec50154
tip_equals_gated_outside_planning: yes
scripts_equal_gated: yes
origin_custom_build_now: 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e
left_right_now: 0 81
origin_sync_scratch_heads_now: none
origin_release_tags_now: none
local_release_tags_now: pre-v1.7.0_gg9
upstream_newest_tag_now: v1.7.0
upstream_main_now: 83808df9a0993cf49b2ceaa4633c782e550c0180
upstream_prs_unchanged: yes
upstream_issue_870_now: open 0
origin_open_prs_now: none
unpublished_commits_now: 81
utc_today: 2026-11-07
changelog_heading: # 1.7.0_gg9, Unreleased
clickhouse_version_equal_suite: yes
digest_equal_suite: yes
merge_message_commit: 5d011d3eb563268a6c1095e30024bd4b2b67ce5f
merge_message_subject: Merge sync/v1.7.0: release v1.7.0_gg9
merge_message_last_line: Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
rehearsal_attr: rehearsal: PASS
rehearsal_plain: rehearsal: PASS
rehearsal_d_parents: 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e 7518036abe517e1647f28f820eb3019c9a1e41b9
rehearsal_d_tree_equal: yes
rehearsal_d_subject: Merge sync/v1.7.0: release v1.7.0_gg9
rehearsal_d_version: v1.7.0_gg9
rehearsal_d_baseline: v1.7.0_gg8
rehearsal_d_allowlist_present: yes
rehearsal_d_rule_present: yes
rehearsal_rollback_version: v1.7.0_gg8
rehearsal_rollback_rule_present: no
rehearsal_rollback_tree_equals_tag: yes
rehearsal_gradlew_bat_trap: no
rehearsal_revert_restores_tree: yes
rehearsal_cleaned: yes
worktrees_after: 1
data_destroying_text: none
rollback_statement_scope: consequence-only
hygiene_message: clean
```

The rehearsed tip is the HEAD at the start of this plan (`7518036a`); it equals the gated head outside `.planning` and under `.planning/scripts`, so the only differences are evidence and records. Recheck 3 was read before the merge-message commit (it printed 80 unpublished commits; the live count after that commit is 81, and every later commit adds one, so the bundle and the U1 pre-checks read the count live). The upstream pull requests 861, 855 and 854 are open and 788 closed, all unmerged, as in E-01; the upstream issue 870 is still open with no comment (`upstream_issue_870_now`). The two dry-run merges `D` (one per mode) were built by `51-rehearse.sh` in throwaway detached worktrees, each with two parents (`3f09b98d` and the tip) and the tip's tree; the rollback to `pre-v1.7.0_gg9` left a tree equal to that tag with `VERSION` `v1.7.0_gg8` and the #870 rule gone, and a revert restored `D`'s tree. No `gradlew.bat` trap appeared in either mode. Both worktrees were removed by the script and `git worktree list` shows one entry; the dry-run commits are unreferenced objects, were never pushed and are never used again. The 71 lines the release adds to `CHANGELOG.md` and `docs/FORK-DELTA.md` state the `_version` consequence of a rollback and no command, and hold none of the data-destroying phrases. `SELECT version()` (26.10.3.7) and the image digest equal E-10's.

Recorded 2026-11-07T22:57:09Z.

Verdict: pass

### E-13: The approval bundle, the handoffs and the runbook are written

Backs: REL-03 (the plan set stops at the user's gate: one word per origin step, exact refspecs, nothing pushed), ROADMAP Phase 51 criterion 5, U-4, PL-1, PL-12.

```sh
python3 -I .planning/phases/51-review-release-publication/51-evidence-check.py get .planning/phases/51-review-release-publication/51-COMMAND-EVIDENCE.md E-09 gated_head
grep -c 'G3b' .planning/phases/51-review-release-publication/51-APPROVAL-BUNDLE.md
python3 -I -c '<question numbers 1 to 11 found at a line start of the bundle>' .planning/phases/51-review-release-publication/51-APPROVAL-BUNDLE.md
tail -1 .planning/phases/51-review-release-publication/51-APPROVAL-BUNDLE.md
cat <the four 51-USER-DISPATCH files> | grep -E '^git push'
grep -qF 'refs/gsd/release-m-v1.7.0_gg9' .planning/phases/51-review-release-publication/51-ORCHESTRATOR-RUNBOOK.md
python3 -I .planning/phases/51-review-release-publication/51-hygiene-check.py --strict <the bundle, the runbook and the four handoffs>
git diff --name-only --diff-filter=AM -z 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e HEAD | xargs -0 python3 -I .planning/phases/51-review-release-publication/51-hygiene-check.py
```

```text
bundle_gated_head: c931eac48954b827af66fdee08c24a44fec50154
bundle_words: G3; G3b; G4; G5; G6a; G6b
bundle_questions: 11
bundle_ready_line: yes
bundle_unpublished_commits: 81
handoff_files: 4
runbook_has_m_ref: yes
push_commands: git push origin "${X0}:refs/heads/sync/v1.7.0"; git push origin "${M}:refs/heads/custom_build"; git push origin refs/tags/pre-v1.7.0_gg9; git push origin --delete refs/heads/sync/v1.7.0
forbidden_flags_in_push_lines: none
release_tag_pushed_by_hand: no
hygiene_scan: clean
known_default_hits: 9 default-mode hits in older text and plan-time files, none in the files this plan writes: 49-SECURITY.md:21; 49-SECURITY.md:109; 50-01-PLAN.md:138; 50-03-PLAN.md:90; 50-REVIEW.md:59; 51-RESEARCH.md:394; 51-RESEARCH.md:395; 51-REVIEW.md:99; docs/FORK-DELTA.md:47
```

The bundle names the gated head and the rehearsed tip, carries one word per origin step (G3 for U1, G3b for U2, G4 for the build of `M'` and U3, G5 for U4, G6a for U5a, G6b for U5b), asks eleven questions and ends with the line `Ready for the user's direct approval.` It carries the live count of what U1 publishes (81, `.planning` history included) and the two deviations of plan 51-03 as questions: `integrationTest` green only on `-PjavaVersion=21` (the default OpenJ9 17 toolchain fails with `JVMCFRE199E`), and 8 `ExactlyOnceTest` cases skipped on a standalone ClickHouse; the allow-list has 8 rows, not the 7 projected. The four handoffs hold exactly four `git push` lines, each with an exact refspec; none uses a force, tags, all or mirror option and none pushes `v1.7.0_gg9`. The runbook gives the DATE step, the build of `M'` on `3f09b98d` at `refs/gsd/release-m-v1.7.0_gg9` rehearsed with `51-rehearse.sh at`, GET-only read-backs, contingencies C-1 to C-8, the evidence sequence from E-19 and the executor boundary. The default-mode scan of the files added or modified since `3f09b98d` shows only the nine pattern false positives of older text and plan-time files listed above; every file this plan writes passes the strict scan.

Recorded 2026-11-07T23:03:08Z.

Verdict: pass

### E-14: Handoff U1 and U2 (scratch push and dry run)

Backs: REL-03

```sh
# written by plan 51-04, run by the orchestrator on the user's words G3 and G3b, or by the user:
# .planning/phases/51-review-release-publication/51-USER-DISPATCH-1-SCRATCH-DRYRUN.md
```

```text
status: pending
handoff: 51-USER-DISPATCH-1-SCRATCH-DRYRUN.md
```

Recorded 2026-11-07T23:03:08Z.

Verdict: pending (user's direct word, orchestrator-inline tail)

### E-15: Handoff U3 (merge M' into custom_build)

Backs: REL-03

```sh
# written by plan 51-04, run by the orchestrator on the user's word G4, or by the user:
# .planning/phases/51-review-release-publication/51-USER-DISPATCH-2-CUSTOM-BUILD-PUSH.md
```

```text
status: pending
handoff: 51-USER-DISPATCH-2-CUSTOM-BUILD-PUSH.md
```

Recorded 2026-11-07T23:03:08Z.

Verdict: pending (user's direct word, orchestrator-inline tail)

### E-16: Handoff U4 (publish run)

Backs: REL-03

```sh
# written by plan 51-04, run by the orchestrator on the user's word G5, or by the user:
# .planning/phases/51-review-release-publication/51-USER-DISPATCH-3-PUBLISH.md
```

```text
status: pending
handoff: 51-USER-DISPATCH-3-PUBLISH.md
```

Recorded 2026-11-07T23:03:08Z.

Verdict: pending (user's direct word, orchestrator-inline tail)

### E-17: Handoff U5a and U5b (pre-tag push and scratch-branch deletion)

Backs: REL-03

```sh
# written by plan 51-04, run by the orchestrator on the user's words G6a and G6b, or by the user:
# .planning/phases/51-review-release-publication/51-USER-DISPATCH-4-PRETAG-CLEANUP.md
```

```text
status: pending
handoff: 51-USER-DISPATCH-4-PRETAG-CLEANUP.md
```

Recorded 2026-11-07T23:03:08Z.

Verdict: pending (user's direct word, orchestrator-inline tail)

### E-18: Phase 51 closes locally: requirements, deferred must-haves, wording changes, nothing pushed

Backs: REL-01, REL-02, REL-03, REV-01, ROADMAP Phase 51 criteria 1 to 5, U-4.

```sh
git ls-remote origin refs/heads/custom_build
git ls-remote --tags origin 'v1.7.0_gg9*' 'pre-v1.7.0_gg9*'
git ls-remote --heads origin 'sync/*' 'scratch/*'
git branch -r --contains HEAD
git rev-parse 'pre-v1.7.0_gg9^{commit}'
git tag -l 'v1.7.0_gg9'
git diff --name-only c931eac48954b827af66fdee08c24a44fec50154 HEAD
head -1 CHANGELOG.md
python3 -I .planning/phases/51-review-release-publication/51-recheck.py --expect origin_custom_build=3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e origin_release_tags=none
git add .planning/phases/51-review-release-publication/51-LOCAL-CLOSE-RECORD.md && git commit -F <message>
```

```text
origin_custom_build_final: 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e
origin_release_tags_final: none
origin_sync_scratch_final: none
branch_on_origin: no
local_pre_tag: 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e
local_release_tag: none
after_gated_head_paths: evidence-and-records-only
changelog_heading_final: # 1.7.0_gg9, Unreleased
rel01_status: satisfied locally except the date clause
rel01_date_clause: tail-pending (DATE commit before U1)
criterion5_status: pending
rel03_status: pending
index_pending: E-14; E-15; E-16; E-17
phase_state: local-complete, publication pending the user's words
close_record_commit: ff4de68fb6730b2d26cb5580428b8d754f00b003
```

`after_gated_head_paths` reads `evidence-and-records-only` with this reading of the plan's wording: every path changed since the gated head is under `.planning/phases/51-review-release-publication/` except the three planning bookkeeping files `.planning/REQUIREMENTS.md`, `.planning/ROADMAP.md` and `.planning/STATE.md`, which the orchestrator-run bookkeeping commit of plan 51-03 changed; no path outside `.planning` and none under `.planning/scripts` changed since the gated head (E-12 `tip_equals_gated_outside_planning` and `scripts_equal_gated`, re-read here with the same commands). The plan's verify clause as written would reject those three files; it is recorded as a deviation of the plan text, not a change to the evidence. Origin was re-read with GET calls and `ls-remote` only: `custom_build` still reads `3f09b98d`, no gg9 tag or `sync/*` head exists, no remote branch contains the local tip, and the local `pre-v1.7.0_gg9` names `3f09b98d`. REL-01's date clause is not claimed: the heading reads `Unreleased` until the orchestrator's DATE commit. REL-03 and criterion 5 stay pending the user's direct words; E-14 to E-17 stay pending forever.

Recorded 2026-11-07T23:04:33Z.

Verdict: pass

### E-19: The user's answers to the approval bundle

Backs: REL-03 (the user's direct words), U-4.

```text
asked_via: AskUserQuestion, answered directly by the user to the orchestrator
q2_q3_test_evidence: Accept as is (Recommended)
q4_q5_q7_q11_plan: Approve all (Recommended)
q6_push_day: Today's UTC date (Recommended); the user then chose "Wait until 00:00 UTC (Recommended)" because UTC read 23:14 on 2026-11-07
G3: "Yes, G3: do U1 only" (U1 only; U2, U3, U4, U5a and U5b each need their own later word)
received_by: the orchestrator, directly
```

Verdict: pass

### E-20: The date commit

Backs: REL-01 date clause, ROADMAP Phase 51 criterion 2.

```sh
date -u +%F
git diff --numstat HEAD^ HEAD
git show HEAD^:CHANGELOG.md | head -1
python3 -I .planning/phases/51-review-release-publication/51-id-scan.py HEAD CHANGELOG.md
```

```text
utc_date: 2026-11-08
date_commit: 92524143afb86ae1b72237e2656bf41a723245a9
numstat: 1 1 CHANGELOG.md
heading_before: # 1.7.0_gg9, Unreleased
heading_after: # 1.7.0_gg9, 2026-11-08
rest_of_file_identical: yes
id_scan: ids: hits=0
```

Verdict: pass

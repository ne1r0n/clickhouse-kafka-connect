# Phase 50: Command evidence

- **Base commit:** `local_head` = `8d7d5d6ac14ce2a8f1146245af003b8773d6bade` (HEAD when plan 50-01 started, branch `sync/v1.7.0`).
- **Shell:** macOS zsh, multi-line logic under `/bin/bash` or `python3 -I`. Gradle is run as `env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain ...`; ClickHouse-backed runs prefix `CLICKHOUSE_VERSION=latest CLIENT_VERSION=V2`.
- **Docker:** colima profile `vz`.
- **Date (UTC):** 2026-11-07.
- **Entry format:** each entry has a `### E-NN: {title}` heading, a `Backs:` line, an `sh` fence with the commands as run, a `text` fence of `key: value` lines (keys match `[a-z0-9_]+`, one fact per line, no key twice) with free text allowed after the fence, a UTC timestamp line, and a final line `Verdict: pass`, `Verdict: fail`, `Verdict: pending ({reason})` or `Verdict: unmeasured ({reason})`.
- **Rule:** a fail or pending verdict is fixed by re-measuring in a new run, never by editing the evidence.
- **Helpers:** `50-evidence-check.py`, `50-testcase-status.py`, `50-doc-tool.py` and `50-doc-edits.json` are read-only plan-time files; they are never edited.
- **Decision A-1 (user-confirmed):** the document acceptance reads "five paragraphs only": the five FORK-DELTA paragraphs that carry older planning identifiers are reworded to carry no identifier, and the rest of the file keeps its identifiers.
- **Commit authorization:** the local atomic commits that the tasks of plans 50-01 to 50-04 name are authorized by the user's GSD run; nothing is pushed and no history is rewritten.
- **No push happens in Phase 50.** Reads use `git fetch origin`, `git ls-remote` and `gh api` only.

## Index

| Entry | Requirement | Plan | Verdict |
|-------|-------------|------|---------|
| E-01 | TMO-01, TMO-02, LIF-01, FIX-01, DOC-01, DOC-02 | 50-01 | pass |
| E-02 | TMO-01, TMO-02 | 50-01 | pass |
| E-03 | TMO-01, TMO-02 | 50-01 | pass |
| E-04 | TMO-01, TMO-02 | 50-01 | pass |
| E-05 | LIF-01 | 50-02 | pass |
| E-06 | LIF-01 | 50-02 | pass |
| E-07 | LIF-01, DOC-02 | 50-02 | pass |
| E-08 | FIX-01, DOC-01, DOC-02, TMO-01, TMO-02, LIF-01 | 50-03 | pending (plan 50-03) |
| E-09 | TMO-01, TMO-02, LIF-01, FIX-01 | 50-04 | pending (plan 50-04) |
| E-10 | TMO-01, TMO-02, LIF-01, FIX-01, DOC-01, DOC-02 | 50-04 | pending (plan 50-04) |

### E-01: Pre-flight and baseline on the untouched base

Backs: TMO-01, TMO-02, LIF-01, FIX-01, DOC-01, DOC-02, ROADMAP Phase 50 criterion 1 (a green baseline on the untouched tip, so every later red and every added row is attributable to this phase).

```sh
git rev-parse HEAD
git rev-parse --abbrev-ref HEAD
git status --porcelain
colima list
md5 -q .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py
md5 -q .planning/phases/50-help-text-partition-close-document-fixes/50-testcase-status.py
md5 -q .planning/phases/50-help-text-partition-close-document-fixes/50-doc-tool.py
md5 -q .planning/phases/50-help-text-partition-close-document-fixes/50-doc-edits.json
md5 -q .planning/milestones/v1.7.0_gg8-phases/49-release-publication/49-id-scan.py
md5 -q .planning/milestones/v1.7.0_gg8-phases/49-release-publication/49-hygiene-check.py
git ls-files --error-unmatch .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py .planning/phases/50-help-text-partition-close-document-fixes/50-testcase-status.py .planning/phases/50-help-text-partition-close-document-fixes/50-doc-tool.py .planning/phases/50-help-text-partition-close-document-fixes/50-doc-edits.json
git fetch origin
git rev-parse origin/custom_build
git log --format=%h 3f09b98d..origin/custom_build
git rev-list --left-right --count origin/custom_build...HEAD
git ls-remote origin refs/heads/sync/v1.7.0
git ls-remote --tags origin 'refs/tags/v1.7.0_gg9*'
cat VERSION
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py anchors .planning/scripts/fork-anchors.txt --rows 220
grep -cF 'On client V2 with async=false (the default), an insert whose batch has been sent' src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkConfig.java   # one grep per phrase named in the keys below
grep -cF '} finally {' src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTask.java   # and the two close(partitions) lines
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-doc-tool.py check .planning/phases/50-help-text-partition-close-document-fixes/50-doc-edits.json help_text
python3 -I .planning/milestones/v1.7.0_gg8-phases/49-release-publication/49-id-scan.py HEAD docs/FORK-DELTA.md
python3 -I .planning/milestones/v1.7.0_gg8-phases/49-release-publication/49-id-scan.py HEAD CHANGELOG.md
rm -rf build/test-results/testUnit
DOCKER_HOST=unix:///nonexistent.sock env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain testUnit --rerun > /tmp/gsd50/exec/testunit-base.log 2>&1
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py junit build/test-results/testUnit
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py failed build/test-results/testUnit
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py junit build/test-results/testUnit --class .InsertTimeoutHelpTextPinUnitTest   # and the three other classes
rm -rf /tmp/gsd50/exec/xml-base-testunit && cp -R build/test-results/testUnit /tmp/gsd50/exec/xml-base-testunit
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-testcase-status.py dump /tmp/gsd50/exec/xml-base-testunit /tmp/gsd50/exec/status-base-testunit.tsv
rm -rf build/test-results/test
CLICKHOUSE_VERSION=latest CLIENT_VERSION=V2 env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain test --rerun > /tmp/gsd50/exec/suite-base.log 2>&1
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py junit build/test-results/test
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py skips build/test-results/test
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py junit build/test-results/test --class .DedupTokenRetryLiveTest
rm -rf /tmp/gsd50/exec/xml-base-suite && cp -R build/test-results/test /tmp/gsd50/exec/xml-base-suite
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-testcase-status.py dump /tmp/gsd50/exec/xml-base-suite /tmp/gsd50/exec/status-base-suite.tsv
docker run --rm --entrypoint clickhouse clickhouse/clickhouse-server:latest local --query 'SELECT version()'
docker image inspect --format '{{index .RepoDigests 0}}' clickhouse/clickhouse-server:latest
```

```text
local_head: 8d7d5d6ac14ce2a8f1146245af003b8773d6bade
branch: sync/v1.7.0
dirty_paths: M .planning/state.json
colima_vz: Running
evidence_helper_md5: 7123d354f51d45e019837f43b3a30fbc
status_helper_md5: 41f14e07ae7b402ad2e29bfc381a2aff
doc_tool_md5: d16c560bdb5fe7610b8d9639f1cf2647
doc_edits_md5: e85124be9afbc2bb7e108956e3b8a187
id_scan_md5: 0922b7a9ab304cb8a77f181798827ed6
hygiene_md5: 8d18a641065b320e28e571a19679ab98
helpers_tracked: yes
origin_custom_build: 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e
origin_moved: no
origin_new_commits: none
left_right: 1 26
origin_sync_branch: absent
origin_gg9_tag: absent
version_file: v1.7.0_gg8
anchors_mirror: rows=220 bad=0
tmo_async_count: 0
tmo_retried_count: 0
tmo_duplicates_count: 1
tmo_eo_scope_count: 1
tmo_token_scope_count: 0
commit_authorization: local commits by the user's GSD run; no push; no history rewrite
lif_finally_count: 1
lif_removal_count: 1
lif_strategy_close_count: 1
help_text_check_at_base: FAIL
fd_ids_base: ids: hits=739
cl_ids_base: ids: hits=0
fd_quick_task_base: 1
fd_will_be_created_base: 1
baseline_testunit_docker_host: unix:///nonexistent.sock
baseline_testunit_exit: 0
baseline_testunit_tests: 2340
baseline_testunit_failures: 0
baseline_testunit_errors: 0
baseline_testunit_skipped: 2
tmo_pin_tests: 27
stop_pin_tests: 7
debezium_tests: 37
id_guard_tests: 18
unit_pins_failed: 0
baseline_suite_attempts: 2
baseline_suite_exit: 0
baseline_suite_tests: 2943
baseline_suite_failures: 0
baseline_suite_errors: 0
baseline_suite_skipped: 18
baseline_skips: OK skips: named=7 state_mismatch_cases=11 unexpected=0
dedup_live_tests: 8
clickhouse_version: 26.10.3.7
clickhouse_digest: clickhouse/clickhouse-server@sha256:739e099abd1157390960a59e4532d21781d8fde57e6e4151cb920ea02c30b1ce
baseline_java: default toolchain (OpenJ9 semeru-17.0.9)
jvm_crash: no
```

The two behavioural facts at the base: the old exactly-once scoping of the token clause occurs once (`tmo_eo_scope_count`) and the token-scope clause occurs zero times, so the help-text check fails at the base and discriminates.

Suite attempt 1 did not finish: the Gradle test worker hung for more than nine minutes in `UnvettedRetriableCodesWarnUnitTest` (its `closedPort()` helper binds a socket on port 0, closes it and hands that port to a connector start; the colima ssh port forwarder was listening on that same loopback port by then, accepted the connection and never answered, so the client ping waited on a socket read without limit). It was a test-side environment race, not a JVM crash (no core dump, no `javacore`, no exit 255) and not related to any change of this phase. The worker was killed by hand (Gradle exit 1, `BUILD FAILED in 12m 39s`, log kept as `suite-base-attempt1-hung.log`), the XML snapshot of that attempt was discarded, and attempt 2 was run once with the same command: green in 3 min 13 s, the figures above. Plans 50-02 to 50-04 may meet the same race on a full-suite run; a hung worker of that class is re-run once and recorded, as here.

Recorded 2026-11-07T18:22:37Z.

Verdict: pass

### E-02: Help-text pin red on the unchanged text, and the expected added rows written down before the fix

Backs: TMO-01, TMO-02, ROADMAP Phase 50 criterion 1 (the pin was seen red on the unchanged text for the stated reason before any `src/main` edit).

```sh
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-doc-tool.py apply .planning/phases/50-help-text-partition-close-document-fixes/50-doc-edits.json pin
git diff --quiet 8d7d5d6ac14ce2a8f1146245af003b8773d6bade -- src/main
rm -rf build/test-results/testUnit
DOCKER_HOST=unix:///nonexistent.sock env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain testUnit --rerun --tests '*InsertTimeoutHelpTextPinUnitTest*' > /tmp/gsd50/exec/red-tmo.log 2>&1
rm -rf /tmp/gsd50/exec/xml-tmo-red && cp -R build/test-results/testUnit /tmp/gsd50/exec/xml-tmo-red
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-testcase-status.py dump /tmp/gsd50/exec/xml-tmo-red /tmp/gsd50/exec/status-tmo-red.tsv
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py junit /tmp/gsd50/exec/xml-tmo-red --class .InsertTimeoutHelpTextPinUnitTest
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py failed /tmp/gsd50/exec/xml-tmo-red --expect InsertTimeoutHelpTextPinUnitTest#H5 InsertTimeoutHelpTextPinUnitTest#H18 InsertTimeoutHelpTextPinUnitTest#H19 InsertTimeoutHelpTextPinUnitTest#H20 'InsertTimeoutHelpTextPinUnitTest#On client V2, an insert whose batch has been sent and whose server keeps sending progress headers runs to its natural end' 'InsertTimeoutHelpTextPinUnitTest#and ClickHouse drops duplicates'
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-testcase-status.py count /tmp/gsd50/exec/status-tmo-red.tsv .InsertTimeoutHelpTextPinUnitTest PASS
grep -o 'type="[^"]*"' /tmp/gsd50/exec/xml-tmo-red/*.xml | sort | uniq -c
shasum -a 256 src/test/java/com/clickhouse/kafka/connect/sink/InsertTimeoutHelpTextPinUnitTest.java
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-testcase-status.py select /tmp/gsd50/exec/tmo-all.tsv PASS /tmp/gsd50/exec/status-tmo-red.tsv .InsertTimeoutHelpTextPinUnitTest
shasum -a 256 .planning/phases/50-help-text-partition-close-document-fixes/50-tmo-expected-added.tsv
```

```text
pin_apply: OK apply: pin
red_src_main_identical_to_base: yes
red_docker_host: unix:///nonexistent.sock
red_exit: 1
red_tests: 32
red_failures: 6
red_errors: 0
red_pass: 26
red_failed_names: H5, H18, H19, H20, the retired phrase 'On client V2, an insert whose batch has been sent ...', the retired phrase 'and ClickHouse drops duplicates'
red_failure_type: org.opentest4j.AssertionFailedError
red_test_sha256: 660e65aa4e33f5888b28085117ec5316123ffb3441d746158c352c94a6043d38
expected_added_rows: 5
expected_added_sha256: cdf9664f2331a7cd315a10997b3ac196e42fb08de11d7cfcddd88ce8817f48e0
```

The red exit of 1 is the expected Gradle result of six failing assertions. The five expected added rows are the pin testcases that exist after the edit and not in the baseline status dump: `H18`, `H19`, `H20` and the two new retired phrases; `H5` keeps its name, so it is not an added row. The list is committed while `ClickHouseSinkConfig.java` still equals the base commit and the pin file is still uncommitted.

Recorded 2026-11-07T18:23:50Z.

Verdict: pass

### E-03: Help-text fix commit: two replacements, pin green, scope, anchors

Backs: TMO-01, TMO-02, ROADMAP Phase 50 criterion 1 (the help text carries the `async=false` scope, the token scope and the deduplication-log condition; the pin is green with an unchanged test file; the `ClickHouseSinkConfig` diff is the documentation string only).

```sh
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-doc-tool.py apply .planning/phases/50-help-text-partition-close-document-fixes/50-doc-edits.json help_text anchors_tmo
rm -rf build/test-results/testUnit
DOCKER_HOST=unix:///nonexistent.sock env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain testUnit --rerun --tests '*InsertTimeoutHelpTextPinUnitTest*' > /tmp/gsd50/exec/green-tmo.log 2>&1
rm -rf /tmp/gsd50/exec/xml-tmo-green && cp -R build/test-results/testUnit /tmp/gsd50/exec/xml-tmo-green
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py junit /tmp/gsd50/exec/xml-tmo-green --class .InsertTimeoutHelpTextPinUnitTest
shasum -a 256 src/test/java/com/clickhouse/kafka/connect/sink/InsertTimeoutHelpTextPinUnitTest.java
DOCKER_HOST=unix:///nonexistent.sock env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain testUnit --rerun --tests '*SourcePlanningIdGuardUnitTest*' > /tmp/gsd50/exec/neighbours-tmo.log 2>&1
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-doc-tool.py same 8d7d5d6ac14ce2a8f1146245af003b8773d6bade .planning/phases/50-help-text-partition-close-document-fixes/50-doc-edits.json help_text pin anchors_tmo
git diff --numstat -- src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkConfig.java
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py anchors .planning/scripts/fork-anchors.txt --rows 223
grep -cF 'On client V2 with async=false (the default), an insert whose batch has been sent' src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkConfig.java   # one grep per phrase named in the keys below
git worktree add --detach /tmp/gsd50/fmt HEAD   # copy each changed Java file in, run spotlessApply there, cmp, remove the worktree
git add src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkConfig.java src/test/java/com/clickhouse/kafka/connect/sink/InsertTimeoutHelpTextPinUnitTest.java .planning/scripts/fork-anchors.txt
git commit -F /tmp/gsd50/exec/msg-fix.txt
```

```text
fix_apply: OK apply: help_text anchors_tmo
green_tests: 32
green_failures: 0
green_errors: 0
test_sha256_unchanged: yes
neighbours_failed: 0
same_check: OK same: help_text pin anchors_tmo
cfg_numstat: 4 2
anchors_mirror: rows=223 bad=0
tmo_async_count: 1
tmo_retried_count: 1
tmo_duplicates_count: 0
tmo_eo_scope_count: 0
tmo_token_scope_count: 1
fmt_cfg: preexisting
fmt_pin: identical
tmo_fix_commit: 6e0908283ada282fc2717d655d58ab99b91b1e6d
```

`fmt_cfg` is `preexisting`: Spotless rewrites `ClickHouseSinkConfig.java` at the base commit as well, and what it moves is the import block (static import placement) on lines this fix does not touch; the formatted copy of the fixed file differs from the formatted base copy only on the three replaced documentation-string lines and their neighbours, so no line this fix changed is rewritten and the main-tree file was kept as committed. The fix commit holds exactly the config file, the pin and the anchors file.

Recorded 2026-11-07T18:24:41Z.

Verdict: pass

### E-04: Help-text fix gate: testUnit with Docker unreachable and the per-testcase delta

Backs: TMO-01, TMO-02, ROADMAP Phase 50 criterion 1 (the fix is gated on its own tree: nothing was lost and exactly the five planned testcases were added).

```sh
git merge-base --is-ancestor 6e0908283ada282fc2717d655d58ab99b91b1e6d HEAD
git diff --quiet 6e0908283ada282fc2717d655d58ab99b91b1e6d HEAD -- src
rm -rf build/test-results/testUnit
DOCKER_HOST=unix:///nonexistent.sock env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain testUnit --rerun > /tmp/gsd50/exec/testunit-tmo-gate.log 2>&1
rm -rf /tmp/gsd50/exec/xml-tmo-gate-testunit && cp -R build/test-results/testUnit /tmp/gsd50/exec/xml-tmo-gate-testunit
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-testcase-status.py dump /tmp/gsd50/exec/xml-tmo-gate-testunit /tmp/gsd50/exec/status-tmo-gate-testunit.tsv
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py junit /tmp/gsd50/exec/xml-tmo-gate-testunit
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py failed /tmp/gsd50/exec/xml-tmo-gate-testunit
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-testcase-status.py delta /tmp/gsd50/exec/status-base-testunit.tsv /tmp/gsd50/exec/status-tmo-gate-testunit.tsv .planning/phases/50-help-text-partition-close-document-fixes/50-tmo-expected-added.tsv
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py junit /tmp/gsd50/exec/xml-tmo-gate-testunit --class .InsertTimeoutHelpTextPinUnitTest   # and the three other classes
```

```text
gate_testunit_exit: 0
gate_testunit_tests: 2345
gate_testunit_failures: 0
gate_testunit_errors: 0
gate_testunit_skipped: 2
tmo_delta: delta: removed=0 added=5 expected=5 match=yes
tmo_pin_tests: 32
stop_pin_tests: 7
debezium_tests: 37
id_guard_tests: 18
```

The gate count is the E-01 baseline of 2340 plus the five expected rows; no JVM crash file was left in the repository root.

Recorded 2026-11-07T18:25:41Z.

Verdict: pass

### E-05: close(partitions) pin red on the unchanged tree, and the expected added rows written down before the fix

Backs: LIF-01, ROADMAP Phase 50 criterion 2 (the pin was seen red on the unchanged tree for the stated reason before any `src/main` edit).

```sh
git rev-parse HEAD
git status --porcelain
md5 -q .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py   # and the three other plan-time files
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py anchors .planning/scripts/fork-anchors.txt --rows 223
grep -cF '} finally {' src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTask.java
git diff --name-only 6e0908283ada282fc2717d655d58ab99b91b1e6d HEAD -- src
git diff --numstat -- src/test/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTaskStopUnitTest.java
grep -nE '^import (static )?org\.mockito|@Tag|extends ClickHouseBase' src/test/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTaskStopUnitTest.java
git diff --quiet e212c3c6af0981596e6da9b54eb1e42b2cdd9387 -- src/main
rm -rf build/test-results/testUnit
DOCKER_HOST=unix:///nonexistent.sock env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain testUnit --rerun --tests '*ClickHouseSinkTaskStopUnitTest*' > /tmp/gsd50/exec/red-lif.log 2>&1
rm -rf /tmp/gsd50/exec/xml-lif-red && cp -R build/test-results/testUnit /tmp/gsd50/exec/xml-lif-red
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-testcase-status.py dump /tmp/gsd50/exec/xml-lif-red /tmp/gsd50/exec/status-lif-red.tsv
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py junit /tmp/gsd50/exec/xml-lif-red --class .ClickHouseSinkTaskStopUnitTest tests=14 failures=3 errors=0
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py failed /tmp/gsd50/exec/xml-lif-red --expect ClickHouseSinkTaskStopUnitTest#proxyRemovalFailureStillClosesTheDeliveryStrategy ClickHouseSinkTaskStopUnitTest#proxyRemovalFailureStillDropsTheBufferedRecordsOfEachShippedStrategy
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-testcase-status.py count /tmp/gsd50/exec/status-lif-red.tsv .ClickHouseSinkTaskStopUnitTest FAIL   # and PASS
grep -o 'type="[^"]*"' /tmp/gsd50/exec/xml-lif-red/*.xml | sort | uniq -c
shasum -a 256 src/test/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTaskStopUnitTest.java
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-testcase-status.py select /tmp/gsd50/exec/lif-all.tsv PASS /tmp/gsd50/exec/status-lif-red.tsv .ClickHouseSinkTaskStopUnitTest
shasum -a 256 .planning/phases/50-help-text-partition-close-document-fixes/50-lif-expected-added.tsv
```

```text
lif_base: e212c3c6af0981596e6da9b54eb1e42b2cdd9387
dirty_paths: M .planning/state.json
plan_files_md5_ok: yes
anchors_mirror: rows=223 bad=0
lif_finally_count: 1
src_since_f1: none
st_deleted_lines: 0
st_mockito: none
red_src_main_identical: yes
red_docker_host: unix:///nonexistent.sock
red_exit: 1
red_tests: 14
red_failures: 3
red_errors: 0
red_fail_rows: count=3
red_pass_rows: count=11
red_failed_names: ClickHouseSinkTaskStopUnitTest#proxyRemovalFailureStillClosesTheDeliveryStrategy, ClickHouseSinkTaskStopUnitTest#proxyRemovalFailureStillDropsTheBufferedRecordsOfEachShippedStrategy (the AT_LEAST_ONCE_BUFFERED and EXACTLY_ONCE_BUFFERED rows)
red_failure_type: org.opentest4j.AssertionFailedError
red_messages_ok: yes
red_test_sha256: 5912f4fbb90e46f7bc5da524d9d09e672ed83f7ecd861733aefd11e9bb42929a
expected_added_rows: 7
expected_added_sha256: b4d61e6a38f2ba6d0a0424c5273628ee5780fcd2954572133bfa19f950231e3a
```

The first case failed with `the delivery strategy must have been closed once ==> expected: <1> but was: <0>` and both buffered rows failed with `close must drop the records buffered for the closed partition ==> expected: <0> but was: <3>`; the DIRECT row passed because that strategy buffers nothing. The red exit of 1 is the expected Gradle result of three failing assertions. The seven expected added rows are the seven testcases of the five new methods (the parameterized method contributes three rows), listed in the dump order; `50-lif-expected-added.tsv` is committed while `ClickHouseSinkTask.java` still equals the base commit and the pin file is still uncommitted.

Recorded 2026-11-07T18:30:30Z.

Verdict: pass

### E-06: close(partitions) fix commit: try/finally, pin green, scope, anchors

Backs: LIF-01, ROADMAP Phase 50 criterion 2 (when the proxy task's partition removal throws inside `close(partitions)`, the delivery strategy's `close` still runs and the exception reaches the caller; the production diff is the try/finally only).

```sh
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-doc-tool.py apply .planning/phases/50-help-text-partition-close-document-fixes/50-doc-edits.json close_fix anchors_lif
git diff --numstat -- src/main
rm -rf build/test-results/testUnit
DOCKER_HOST=unix:///nonexistent.sock env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain testUnit --rerun --tests '*ClickHouseSinkTaskStopUnitTest*' > /tmp/gsd50/exec/green-lif.log 2>&1
rm -rf /tmp/gsd50/exec/xml-lif-green && cp -R build/test-results/testUnit /tmp/gsd50/exec/xml-lif-green
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py junit /tmp/gsd50/exec/xml-lif-green --class .ClickHouseSinkTaskStopUnitTest tests=14 failures=0 errors=0
shasum -a 256 src/test/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTaskStopUnitTest.java
DOCKER_HOST=unix:///nonexistent.sock env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain testUnit --rerun --tests '*ProxySinkTaskStopUnitTest*' --tests '*SourcePlanningIdGuardUnitTest*' > /tmp/gsd50/exec/neighbours-lif.log 2>&1
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-doc-tool.py same e212c3c6af0981596e6da9b54eb1e42b2cdd9387 .planning/phases/50-help-text-partition-close-document-fixes/50-doc-edits.json close_fix anchors_lif
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py anchors .planning/scripts/fork-anchors.txt --rows 225
grep -cF -e '} finally {' src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTask.java   # and the three other lines
git worktree add --detach /tmp/gsd50/fmt HEAD   # copy each changed Java file in, run spotlessApply there, cmp, remove the worktree
git add src/main/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTask.java src/test/java/com/clickhouse/kafka/connect/sink/ClickHouseSinkTaskStopUnitTest.java .planning/scripts/fork-anchors.txt
git commit -F /tmp/gsd50/exec/msg-lif-fix.txt
```

```text
fix_apply: OK apply: close_fix anchors_lif
green_tests: 14
green_failures: 0
green_errors: 0
test_sha256_unchanged: yes
neighbours_failed: 0
same_check: OK same: close_fix anchors_lif
cst_numstat: 8 5
anchors_mirror: rows=225 bad=0
lif_finally_count: 2
lif_removal_count: 1
lif_strategy_close_count: 1
lif_proxy_stop_count: 1
fmt_cst: identical
fmt_st: identical
lif_fix_commit: 9ec75501e91ed12248afb0d933aa1e91b63c2b33
```

The pin ran green with a byte-identical test file (the sha256 equals the red run's) and the neighbour classes `ProxySinkTaskStopUnitTest` and `SourcePlanningIdGuardUnitTest` ran 24 cases green. The fix commit holds exactly `ClickHouseSinkTask.java` (8 added and 5 deleted lines: the proxy removal in a `try`, the strategy close in the `finally`, no `catch`, no comment), the pin and `fork-anchors.txt`.

Recorded 2026-11-07T18:31:10Z.

Verdict: pass

### E-07: close(partitions) fix gate and FORK-DELTA item 13

Backs: LIF-01, DOC-02 for item 13, ROADMAP Phase 50 criterion 2 (the fix is gated on its own tree, and FORK-DELTA no longer lists the `close(partitions)` residual).

```sh
git diff --quiet 9ec75501e91ed12248afb0d933aa1e91b63c2b33 HEAD -- src
rm -rf build/test-results/testUnit
DOCKER_HOST=unix:///nonexistent.sock env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain testUnit --rerun > /tmp/gsd50/exec/testunit-lif-gate.log 2>&1
rm -rf /tmp/gsd50/exec/xml-lif-gate-testunit && cp -R build/test-results/testUnit /tmp/gsd50/exec/xml-lif-gate-testunit
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-testcase-status.py dump /tmp/gsd50/exec/xml-lif-gate-testunit /tmp/gsd50/exec/status-lif-gate-testunit.tsv
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py junit /tmp/gsd50/exec/xml-lif-gate-testunit
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py failed /tmp/gsd50/exec/xml-lif-gate-testunit
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-testcase-status.py delta /tmp/gsd50/exec/status-tmo-gate-testunit.tsv /tmp/gsd50/exec/status-lif-gate-testunit.tsv .planning/phases/50-help-text-partition-close-document-fixes/50-lif-expected-added.tsv
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-evidence-check.py junit /tmp/gsd50/exec/xml-lif-gate-testunit --class .ClickHouseSinkTaskStopUnitTest   # and the three other classes
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-doc-tool.py apply .planning/phases/50-help-text-partition-close-document-fixes/50-doc-edits.json fd_item13 fd_line39
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-doc-tool.py check .planning/phases/50-help-text-partition-close-document-fixes/50-doc-edits.json fd_item13 fd_line39
git add docs/FORK-DELTA.md
git commit -F /tmp/gsd50/exec/msg-lif-docs.txt
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-doc-tool.py same 9ec75501e91ed12248afb0d933aa1e91b63c2b33 .planning/phases/50-help-text-partition-close-document-fixes/50-doc-edits.json fd_item13 fd_line39
python3 -I .planning/phases/50-help-text-partition-close-document-fixes/50-doc-tool.py ids 8d7d5d6ac14ce2a8f1146245af003b8773d6bade 14e00c7ac97f01b6cb53bcd0fafa072f81734c6c --only item13
python3 -I .planning/milestones/v1.7.0_gg8-phases/49-release-publication/49-id-scan.py 14e00c7ac97f01b6cb53bcd0fafa072f81734c6c docs/FORK-DELTA.md
grep -cF 'so a throw from the first skips the second' /tmp/gsd50/exec/fd-d1.md   # FORK-DELTA at the docs commit
grep -n 'close(partitions)' /tmp/gsd50/exec/fd-d1.md
git diff -U0 9ec75501e91ed12248afb0d933aa1e91b63c2b33 14e00c7ac97f01b6cb53bcd0fafa072f81734c6c -- docs/FORK-DELTA.md   # the + lines to /tmp/gsd50/exec/added-d1.txt
python3 -I .planning/milestones/v1.7.0_gg8-phases/49-release-publication/49-hygiene-check.py --strict /tmp/gsd50/exec/added-d1.txt
```

```text
gate_testunit_exit: 0
gate_testunit_tests: 2352
gate_testunit_failures: 0
gate_testunit_errors: 0
gate_testunit_skipped: 2
lif_delta: delta: removed=0 added=7 expected=7 match=yes
stop_pin_tests: 14
tmo_pin_tests: 32
debezium_tests: 37
id_guard_tests: 18
docs_apply: OK apply: fd_item13 fd_line39
docs_check: OK check: fd_item13 fd_line39
item13_docs_commit: 14e00c7ac97f01b6cb53bcd0fafa072f81734c6c
docs_same: OK same: fd_item13 fd_line39
item13_ids: OK ids
fd_ids_d1: ids: hits=729
residual_sentence_count: 0
close_partitions_lines_ok: yes
added_lines_hygiene: OK hygiene (strict): 1 files, 0 hits
```

The gate count is the E-04 figure of 2345 plus the seven expected rows; no JVM crash file was left in the repository root. The docs commit holds only `docs/FORK-DELTA.md`; item 13 now says that `close(partitions)` runs `deliveryStrategy.close` in a `finally` with its pin, and that the case where both steps throw is not pinned; the writer row counts four residuals.

Recorded 2026-11-07T18:32:20Z.

Verdict: pass

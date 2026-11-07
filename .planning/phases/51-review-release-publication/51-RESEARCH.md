# Phase 51: Review, Release & Publication - Research

**Researched:** 2026-11-07
**Domain:** fork release engineering for `v1.7.0_gg9`: merge-in of the published gg8 tip, version bump, CHANGELOG and FORK-DELTA final pass, orchestrator-run independent review rounds, a generated archive allow-list, three live gates, and a user-gated publication through `release.yaml`
**Confidence:** HIGH for repository, origin, upstream, script and workflow facts (read or measured this session); MEDIUM for anything that needs a runner (the dry run), a build (the allow-list row count, `integrationTest` on the default JVM) or the user's answers at the gates

Labels per claim: `measured` (a command ran this session, output quoted), `read` (a file was opened this session, value quoted), `derived` (follows from measured or read facts, nothing ran for it itself), `[ASSUMED]` (listed in the Assumptions Log). Nothing was pushed, fetched into a branch, tagged or created on origin. Writes were: `git fetch origin` (remote-tracking refs only), two scratch Python files and three scratch directories under `/tmp/gsd51r/`, and two unreferenced git objects (one `git merge-tree --write-tree` tree and one dangling `git commit-tree` probe commit `df2f3da2...`; no ref points at either, `git gc` drops them). The only file written in the repository is this one. Gradle, Docker test runs and any origin write were not run, by instruction. No library, API or ecosystem question arose, so the `research-plan` and `package-legitimacy` seams were not called (nothing is installed).

## Loud items for the orchestrator and the planner (corrections and decisions that change the plan)

1. **`origin/custom_build` did not move. The merge-in brings in exactly one commit, changes no file, and cannot conflict (measured).** After `git fetch origin`: `origin/custom_build` is `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e` (`Merge sync/v1.7.0: release v1.7.0_gg8`, parents `94834763` and `3d832375`, committed 2026-11-06T21:39:05+02:00), unchanged since the Phase 50 record (E-10 `origin_moved_since_e01: no`). `git rev-list --left-right --count origin/custom_build...sync/v1.7.0` prints **`1	53`**; `git rev-list origin/custom_build ^sync/v1.7.0` prints only `3f09b98d`. So ROADMAP criterion 1's "left count of 0 after the merge" is the post-merge reading; today's left count of 1 is that single gg8 merge commit, exactly as at the gg8 publication (the branch continues from the second parent `3d832375`, which is an ancestor of `HEAD`). `git merge-tree --write-tree origin/custom_build HEAD` exits **0** and prints tree `675d1fa245077edb442ab5b532b882b92a2dc0bc`, which equals `HEAD^{tree}` (`git rev-parse 'HEAD^{tree}'`); the tree of `origin/custom_build` is `ee977daf46fcdcf82d5b11ce0e1dceaa54506670`, equal to the tree of `3d832375` (the gg8 pushed head), so `3f09b98d` is a tree-neutral merge of an ancestor. `git diff --stat 3d832375 3f09b98d` and `git diff --stat $(merge-base) origin/custom_build` are empty. Conflict risk: none; files brought in: none. Origin also has no Dependabot or other merge (`git log 3f09b98d..origin/custom_build` is empty; `gh api .../pulls?state=open` printed nothing; origin heads are `custom_build` `3f09b98d` and `main` `bec167d8` only; no `sync/*`, no `scratch/*`; the user's merge-in of anything else would show in this block at the pre-push recheck). A dangling probe merge (`git commit-tree -p HEAD -p origin/custom_build` with `HEAD`'s tree, commit `df2f3da2`) reads: left/right `0	54`, `git merge-base --is-ancestor origin/custom_build <probe>` succeeds, `git diff --quiet HEAD <probe>` succeeds.
2. **Baseline trap, again, in a new shape (measured).** `release.yaml` picks the baseline with `git tag --merged HEAD --list 'v*' | python3 -I .github/scripts/baseline_tag.py "$RELEASE_VERSION"`. For `v1.7.0_gg9` on today's `HEAD` this prints **`v1.7.0_gg7`** (tag `v1.7.0_gg8` is `3f09b98d`, not an ancestor), on the probe merge (and on `origin/custom_build`) it prints **`v1.7.0_gg8`**. A scratch push without the merge-in would compare gg9 against gg7 and fail the compare (the gg8 research measured the same shape, about 120 `UNALLOWED`). The merge-in must precede the gates, the scratch push and the dry run, and the Plan 1 check must read `v1.7.0_gg8` from the baseline pipe after the bump.
3. **Do NOT retarget `PRE_TAG` of the tail gate to `pre-v1.7.0_gg9` (derived from the script read this session).** `verify-merge-invariants.sh` invariant 0 requires `PRE_TAG` (or, for a merge tag, each parent) to be an ancestor of the first parent of the *old* sync merge `12e2cf17`; `pre-v1.7.0_gg9` will name `3f09b98d`, a commit created two milestones later, so it cannot be one. Keep the Phase 48 to 50 form exactly: `PRE_TAG=pre-v1.7.0_gg8 UPSTREAM_REF=83808df9a0993cf49b2ceaa4633c782e550c0180 CONFLICTED_PATHS_FILE=.planning/scripts/conflicted-paths-v1.7.0-tail-3.txt bash .planning/scripts/verify-merge-invariants.sh 12e2cf17cca9f5b17917dd9aceaa38b44f3f8b10 <H>` (`pre-v1.7.0_gg8` is local and on origin at `94834763`, measured). A real tail-gate run over a dangling probe merge of `origin/custom_build` into `HEAD` passed with `PRE_TAG=pre-v1.7.0_gg8` (`invariants: provenance_paths=11 anchor_commits=338 anchor_rows=225 marker_commits=356 anchor_exempt=0 result=PASS`, see "Tail-gate probe result").
4. **`pre-v1.7.0_gg9` is a new local lightweight tag on `3f09b98d` (the published gg8 merge, which is also tag `v1.7.0_gg8`).** It does not exist locally or on origin now (measured: `git tag -l 'pre-v1.7.0_gg9*' 'v1.7.0_gg9*'` prints nothing, and `git ls-remote --tags origin 'v1.7.0_gg9*' 'pre-v1.7.0_gg9*'` and `git ls-remote --heads origin 'sync/*' 'scratch/*'` both print nothing, exit 0). Unlike gg8 there is no wrong-target question: the published tip is the right rollback target, so no retag and no user question about it. The tag is created locally, pushed only by name after the publish run (gg8 U5a).
5. **FORK-DELTA is stale for gg9 in five places that no earlier phase touched (measured).** (a) Row 75 still reads "`VERSION` reads `v1.7.0_gg8`" (line 75). (b) "The raw numbers" has no gg9 row, no gg9 reproduction command and no "From `v1.7.0_gg8` to `v1.7.0_gg9`" paragraph (grep of `gg9` in the file hits only lines 5, 251 and 321). (c) The src/main recount is wrong at gg9: `/tmp/gsd51r/recount.py` prints `v1.7.0_gg8 {'present_at_v170': 63, 'identical': 30, 'import_only': 14, 'modified': 19, 'new': 10, 'differ': 43}` and `HEAD {... 'identical': 29, 'import_only': 14, 'modified': 20, 'new': 10, 'differ': 44}`: `DebeziumRecordConvertor.java` was byte-identical to upstream `v1.7.0` at gg8 (`git diff --quiet v1.7.0 v1.7.0_gg8 -- <file>` exit 0) and now carries the #870 fix. Lines 145 ("30 of the 63 files ... byte-identical ... Of the 33 that differ ... 19 carry fork logic") and 206 ("of the 43 `src/main` files that differ ...") must become 29, 34 and 20 / 44, and the `git diff --quiet v1.7.0 v1.7.0_gg8 -- <file>` commands in those lines move to `v1.7.0_gg9`. (d) The "Measured on the release tip before the release gates" sentence still carries the gg8 totals (2325, 2928, 218 rows). (e) Line 5's release chain and the line 319/321 paragraphs name gg9 only in the "tree that `VERSION` names at the merge" form; the gg9 paragraph at line 321 has no rollback-tag or baseline sentence. Measured figures for the new rows (valid for the release tip because Phase 51 edits no `src build.gradle.kts gradle .github` file): `git diff --shortstat v1.7.0 HEAD -- src build.gradle.kts gradle .github` = `366 files changed, 48361 insertions(+), 1288 deletions(-)`; `-- src/main` = `44 files changed, 3656 insertions(+), 349 deletions(-)`; `v1.7.0_gg8..HEAD` wider `6 files changed, 384 insertions(+), 34 deletions(-)`, `src/main` `3 files changed, 80 insertions(+), 18 deletions(-)`, `src/test` `3 files changed, 304 insertions(+), 16 deletions(-)`, `.github`, `gradle`, `build.gradle.kts`, `src/testFixtures`, `src/integrationTest` empty. The gg8 rows reproduce (`364/47983/1260`, `43/3578/333`), so the method holds. The decision A-6 of Phase 50 says these are measured at the release tip, not before: re-measure at the final tip, do not copy these numbers.
6. **REV-01's reviewer has unreviewed code to read, not just documents (read).** Phase 50's own review (`50-REVIEW.md`, `files_reviewed: 6`) covered `ClickHouseSinkConfig.java`, `ClickHouseSinkTask.java`, the two Phase 50 tests, `CHANGELOG.md` and `docs/FORK-DELTA.md`. It did **not** cover the quick-task #870 change (`DebeziumRecordConvertor.java` +68/-11, `DebeziumRecordConvertorTest.java` +143/-12, fix commit `52de1571`, pin commit `6ee8df3c`, docs commit `4d080ec5`). The non-`.planning` diff since the published gg8 tip (`git diff --numstat 3f09b98d HEAD -- . ':(exclude).planning'`) is exactly eight files: `CHANGELOG.md` 38/0, `docs/FORK-DELTA.md` 18/15, `ClickHouseSinkConfig.java` 4/2, `ClickHouseSinkTask.java` 8/5, `DebeziumRecordConvertor.java` 68/11, `ClickHouseSinkTaskStopUnitTest.java` 143/0, `InsertTimeoutHelpTextPinUnitTest.java` 18/4, `DebeziumRecordConvertorTest.java` 143/12; plus `.planning/scripts/fork-anchors.txt` (+11/-1). Review base: `3f09b98d`.
7. **`315f5de1` is already published.** It is an ancestor of `3f09b98d` (the gg8 round-5 fixes WR-20 and WR-21, two lines in `docs/ROLLOUT-v1.7.0_gg8.md`, subject "docs(49-03): WR-20 and WR-21 ..."). The gg9 reviewer reads that commit as shipped text. WR-21's subject (the help text's unconditional "ClickHouse drops duplicates") is now fixed in code by TMO-02, so row T9 of the gg8 note is true *for the gg8 jar*; the gg9 CHANGELOG bullet is what supersedes it. The gg8 note is a tag copy by convention (the gg7 note stayed one, `git diff --quiet v1.7.0_gg7 HEAD -- docs/ROLLOUT-v1.7.0_gg7.md` exited 0 at gg8); a finding against it is fixed only if factually wrong about gg8, and a finding that says "now stale for gg9" is recorded with that reason.
8. **gg9 differs from gg8 in a way that removes work (read, CONTEXT):** no rollout note (so no note checker, no note-block rollback rehearsal from a note, no `docs/ROLLOUT-v1.7.0_gg9.md` row-by-row review), the scratch branches `scratch/clt-07-*` are gone (origin heads measured above), so there is no U6 and no RLS-06-style confirmation; the roadmap names one `test` suite (gg8 ran two equal ones); `integrationTest` is a required gate now (gg8 skipped it by the user's answer).
9. **The gh state is better than the gg8 notes assumed (measured).** `gh auth status`: logged in as `ne1r0n` (keyring). `gh api` reads work (releases, runs, branches, upstream pulls). Release `v1.7.0_gg8` is id `436945557`, author `github-actions[bot]`, not a draft. The runs on the published `3f09b98d` are exactly: `Nightly Integration Tests ... schedule skipped (42363099929)`, `Release custom_build (publish) success (42284002519)`, `ClickHouse Kafka Connect Tests CI push success (42281577182)`.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions
Copied verbatim from `51-CONTEXT.md` (Mode: auto-generated, discuss skipped via `workflow.skip_discuss`):

**User decisions (2026-11-07, asked at plan time)**
- Publication path: the gg8 recipe. Merge `origin/custom_build` into `sync/v1.7.0` (merge commit, no rebase, no force push); on the user's explicit word push the scratch branch, `--no-ff` merge into `custom_build`, run `release.yaml` for tag and release; rollback tag `pre-v1.7.0_gg9`; the Confluent archive allow-list `confluent-archive-allowlist-v1.7.0_gg9.txt` is generated last from the final tree.
- No operator rollout note for gg9 (the CHANGELOG carries the #870 rollback consequence).
- Phase 50 review findings WR-01..WR-03 and IN-01 were deferred by the user (50-REVIEW-DISPOSITION.md); IN-01 (`VERSION` bump) is this phase's REL-01.

### Claude's Discretion
All implementation choices are at Claude's discretion — discuss phase was skipped per user setting. Use ROADMAP phase goal, success criteria, and codebase conventions to guide decisions. The push to origin happens only on the user's explicit word, given directly to the orchestrator.

### Deferred Ideas (OUT OF SCOPE)
None — discuss phase skipped. Phase 50 review findings WR-01..WR-03 and IN-01 are recorded in 50-REVIEW-DISPOSITION.md.

(Phase boundary, verbatim from the ROADMAP note: "This phase edits no `src/`, test, `build.gradle.kts`, `gradle/` or `.github/` file (Phase 29 D-05). The order is the merge-in (criterion 1), `VERSION` and CHANGELOG (2), the review rounds (3), the gates on the frozen tip (4), then the push gate (5). Push one branch per SHA, because two branches pushed at one SHA cancel each other's run. The approval gate runs orchestrator-inline: executors refuse relayed approvals, and `custom_build` is the protected base branch.")
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| REV-01 | A fresh reviewer reads the WR-20/WR-21 fixes (`315f5de1`) and every gg9 change; each finding is fixed or recorded with a reason | Section 3 (reviewer brief, round rules, disposition rules, the gap-closure return rule), loud items 6 and 7 |
| REL-01 | `VERSION` is `v1.7.0_gg9` and CHANGELOG has a gg9 entry | Section 2 (bump, anchors row, generated-version check, dated heading, CHANGELOG review), loud item 5 (FORK-DELTA places that move with it) |
| REL-02 | The full `test` suite and `integrationTest` pass on the release tip, or each failure is attributed with evidence | Section 4 (gate commands, expected totals, `integrationTest` mechanics, traps) |
| REL-03 | `origin/custom_build` is merged into `sync/v1.7.0` (never a rebase), the push happens only after the user's explicit word, and CI is green on the published SHA | Section 1 (merge-in, measured), Section 5 (publication sequence with each user word), Section 6 (orchestrator-inline versus executor, freeze rule cost) |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

Read this session: `./CLAUDE.md` (imports `AGENTS.md`), `./.claude/CLAUDE.md`, the memory index and the notes it links (`gsd-phase11-orchestration-gotchas`, `gsd-phase15-review-gate-gotchas`, `gsd-phase16-publication-gotchas`, `gsd-phase39-44-orchestration-notes`, `gsd-code-review-fix-gotchas`, `dependabot-merges-on-custom-build`, `openj9-mockito-test-jvm-crash`, `nightly-integration-tests-inherited-red`, `colima-vz-profile`, `zsh-var-colon-modifier-in-git-refspec`). Directives that bind this phase:
- GSD workflow enforcement: repo edits go through a GSD workflow (this phase is one). `AGENTS.md`: do not commit to the branch or change a PR title or description without explicitly asking the user (the plans' local commits are authorised by the user's GSD run, as Phase 50 E-header records); bump `VERSION` and update `CHANGELOG.md` for a release; never upgrade dependencies without asking; never log secrets or record data; Spotless is enforced but `spotlessApply` must not run over the whole tree (46 violations pre-exist; this phase edits no Java).
- `.claude/CLAUDE.md`: tests pin current fork behaviour; code changes only for genuine bug fixes; keep changes additive for rebasability; Docker is colima profile `vz`. Commit trailer for git commit messages: `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>`; PR bodies get the Claude Code line (no PR is planned).
- Memory rules: relayed approvals are refused; the orchestrator (not an executor) spawns a real `gsd-code-reviewer` before the push gate (recurred in Phase 24); reviewer findings use `### <CR|BL|WR|IN>-NN: title` headings; test rollback commands on the publication tip; in zsh write `${M}:refs/...`; no `timeout` binary (poll in a bounded loop); bare `colima start` hits the wrong profile; Dependabot merges diverge origin; `env -u TESTCONTAINERS_HOST_OVERRIDE` before every Gradle call (this shell exports it as a two-line string, measured); never `git clean`; commit `STATE.md` per plan from the orchestrator; zsh `echo` mangles probe JSON, redirect to a file.
- ROADMAP "User-Owned Gates" (read, lines 255-267): a push of any branch, a fourth review round, the `--no-ff` merge into `custom_build`, the publish run and any tag push are blocking-human; `mode: yolo`, `auto_advance` and `skip_discuss` pass none of them.

## Summary

Phase 51 repeats the gg8 Phase 49 recipe on a smaller scope. The published tip `3f09b98d` is the only thing origin holds that the branch lacks, and it is a tree-neutral merge, so the merge-in is a one-commit, zero-file, zero-conflict local merge whose job is to make the runner's baseline select `v1.7.0_gg8` and to satisfy criterion 1. Everything non-`.planning` that gg9 publishes is eight files since the gg8 tip (three `src/main` files, three test files, `CHANGELOG.md`, `docs/FORK-DELTA.md`) plus `VERSION`, one anchors row, and a new allow-list of an expected seven exact rows. The release carries no operator note.

The work that is genuinely new is on the review and the documents: the quick-task #870 code and its pins have had no independent review, FORK-DELTA has five stale places that only this phase can fix (loud item 5), and the gate set now includes `integrationTest` (about 30 to 36 minutes) next to a single full `test` suite. The publication tail is the gg8 tail minus the scratch-branch deletion: U1 push of the scratch branch and its one `tests.yaml` run, an optional U2 dry run, the user's own "publish" and the built `--no-ff` merge `M'` (parents `3f09b98d` and `X0`, tree equal to `X0`), U3 push of `M'` to `custom_build`, U4 the publish dispatch, U5a the pre-tag push by name, U5b deletion of the throwaway `sync/v1.7.0`. Every step that writes to origin is orchestrator-inline on the user's direct word for that exact step.

**Primary recommendation:** four local plans (1: pre-flight, merge-in, `pre-v1.7.0_gg9`, `bump_version.py` commit, CHANGELOG and FORK-DELTA final pass; 2: orchestrator-only review rounds; 3: allow-list last, then testUnit, `test`, `integrationTest`, tail gate on the frozen tip; 4: dry-run merge and rollback rehearsal, approval bundle, handoff files, runbook) plus an orchestrator-inline, user-gated publication tail. Copy the gg8 helpers from the archived phase directory by name (`49-*` to `51-*`), adjust only what Section 7 lists, and settle Open Questions 1 to 5 with the user before the documents freeze.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Merge-in of `origin/custom_build`, `pre-v1.7.0_gg9` tag, bump commit, CHANGELOG, FORK-DELTA | Local repo, executor (`sync/v1.7.0`) | none | Local history and plain files; the bump is one script call and one commit |
| Independent review of the gg9 change set | Orchestrator (spawns `gsd-code-reviewer`) | none | Executors have no Agent tool; an inline review does not count (Phases 15 and 24, recurred) |
| Allow-list generation and compare proof | Local repo, executor (two `createConfluentArchive` builds in `/tmp`) | GitHub runner (repeats the compare in the dry run and the publish run) | Docker-free, same steps as `release.yaml`; the list is a derived artifact |
| `testUnit` (Docker unreachable), `test`, `integrationTest`, tail gate | Local repo, executor (colima `vz`), strictly one Gradle or git-walk job at a time | none | Needs Docker and the pinned `latest` image; overlapping jobs caused timing noise and the colima forwarder race |
| Dry-run merge `D` and rollback rehearsal | Local repo, throwaway detached worktree on `origin/custom_build` (`3f09b98d`) | none | Phase 16 lesson: rehearse on the publication tip |
| Build of `M'` | Orchestrator inline, detached worktree at `3f09b98d` | origin (pushed by SHA) | `custom_build` is protected by GSD rule (GitHub `protected: false`, measured); local `custom_build` is stale at `3a3a15a9` (measured), never check it out or move it |
| Scratch push, `custom_build` push, release dispatches, tag push, branch delete | Orchestrator on the user's direct word per step, or the user | origin / GitHub runner | ROADMAP User-Owned Gates |
| Approval | User, directly to the orchestrator | none | Executors refuse relayed approvals |
| Read-back after each write | Orchestrator, read-only `gh api` GET, `git ls-remote`, `curl` GET | none | No agent runs a re-run, cancel, comment, merge or close |

## Standard Stack

Nothing is added or installed. The phase uses what is in the repository and on the host.

### Core
| Tool | Version | Purpose | Source |
|------|---------|---------|--------|
| `.github/scripts/bump_version.py` | in tree | writes `VERSION` and the `VERSION` row of `fork-anchors.txt` as one staged step, refuses a mismatched row | read (docstring); dry run on scratch copies with `--version-file`/`--anchors-file` printed `v1.7.0_gg9`, exit 0, and changed exactly `VERSION	v1.7.0_gg8	1	BLD-07` to `VERSION	v1.7.0_gg9	1	BLD-07` (measured) |
| `.github/scripts/baseline_tag.py` | in tree | greatest `vX.Y.Z[_ggN]` below `VERSION` among tags read on stdin | measured (`HEAD` -> `v1.7.0_gg7`, `origin/custom_build` and the probe merge -> `v1.7.0_gg8`, for `v1.7.0_gg9`) |
| `.github/scripts/compare_confluent_archives.py` | in tree | entry-by-entry archive compare under an allow-list; refuses a glob starting `*`, `?`, `[` | read (gg8 evidence E-11 mutation outputs) |
| `.planning/scripts/verify-merge-invariants.sh` | in tree | anchor and provenance gate; tail form above | read (header, lines 1-90) |
| Phase 49/50 helpers | archived and in `.planning/phases/50-*` | `49-evidence-check.py` (get, expect, index, rows, junit, skips, failed, anchors, secrets), `49-testcase-status.py` (dump, select, delta, count), `49-allowlist-check.py` (rows, cover, same-globs), `49-review-check.py` (round, rounds, agents, disposition, `--max-rounds`), `49-hygiene-check.py`, `49-id-scan.py`, `49-path-check.py`, `49-doc-check.py` | all under `.planning/milestones/v1.7.0_gg8-phases/49-release-publication/`; Phase 50 ran several of them from there directly (50-COMMAND-EVIDENCE E-01 `md5` and invocation lines) |
| Host | git 2.50.1 (Apple Git-155), Python 3.14.8, `gh` authenticated as `ne1r0n`, colima profile `vz` running (8 CPU, 16 GiB), Docker client 29.8.2 / server 27.4.0, JDK 21.0.12.1 (Homebrew) default on PATH, Semeru 17.0.9 OpenJ9 installed (three entries) | scripts, reads, suites | measured |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Keep the scratch push and the dry run (U2) | Skip U2 and let the publish run be the first compare run on a runner | U2 is 2.5 minutes in gg8 (E-24) and proves the baseline worktree build and the compare chain before anything is published; skipping it makes the publish run the first exercise (it fails before `Publish release` if wrong, but the `tests.yaml` SHA is already on `custom_build`). Recommend keeping it, asked at the bundle |
| One `test` suite (ROADMAP) | Two equal suites as in gg8 | Roadmap criterion 4 says one cache-busted suite; a second adds about 3.5 minutes and gives an equal-per-testcase proof. Offer at the bundle; not required |
| Tail-form invariants gate on the frozen tip (Phases 45 to 50) | Cumulative `54e63648 H` (gg7, about 45 to 50 minutes) | Tail form is the gate every gg8 and gg9 phase used (`anchor_rows=225`); recommend the tail form once, on an explicit SHA |

**Installation:** none. **Version verification:** not applicable (no package).

## Package Legitimacy Audit

No external package is installed or recommended; the gate does not apply. `gradle/libs.versions.toml`, `build.gradle.kts` and `.github` are unchanged since `v1.7.0_gg8` (`git diff --stat v1.7.0_gg8 HEAD -- build.gradle.kts gradle .github` prints nothing, measured). **Packages removed due to [SLOP] verdict:** none. **Packages flagged [SUS]:** none.

## Architecture Patterns

### System Architecture Diagram

```
LOCAL (executors; sync/v1.7.0 @ 94861aab+; nothing pushed)                 ORIGIN / GITHUB (every write on the user's direct word)
------------------------------------------------------------                ------------------------------------------------------
W0 read-only recheck: origin custom_build == 3f09b98d, left/right 1/53, no sync/* scratch/* heads,
   no v1.7.0_gg9 or pre-v1.7.0_gg9 tags, upstream tags/main/PRs, `latest` digest
W1 merge origin/custom_build -> sync (tree-neutral, 1 commit) ; git tag pre-v1.7.0_gg9 3f09b98d (local)
   bump_version.py gg -> ONE commit {VERSION, fork-anchors.txt} ; clean generateVersionFile ; baseline pipe -> v1.7.0_gg8
   CHANGELOG gg9 review/complete (heading `Unreleased`) ; FORK-DELTA final pass (loud item 5), numbers measured once
W2 ORCHESTRATOR: fresh gsd-code-reviewer rounds on 3f09b98d..HEAD (<=3; 4th needs user) -> fixes -> dispositions -> FROZEN
W3 allow-list generated LAST (gg8-tag export + tip export, compare, 3 mutations) -> commit
   gates on head H, one at a time: testUnit (Docker unreachable) | test --rerun on latest x V2 | integrationTest | tail gate | anchors mirror
W4 dry-run merge D of X0 onto origin/custom_build + rollback rehearsal + approval bundle + handoffs + runbook
        | user's direct "go" (G3)
        v
DATE  one-line CHANGELOG heading date commit (UTC push day), numstat 1/1, before U1
U1 ---------------------------------------------------------------------->  push X0 -> refs/heads/sync/v1.7.0 -> tests.yaml (exactly 1 run, green)
U2 ---------------------------------------------------------------------->  dispatch release.yaml from sync/v1.7.0 (always a dry run): baseline gg8, COMPARE, draft+delete
        | user's own direct "publish" (G4)
        v
O  build M' = merge --no-ff X0 onto 3f09b98d (detached worktree), tree(M') == tree(X0), rollback rehearsal on M'
U3 ---------------------------------------------------------------------->  push M' -> refs/heads/custom_build (non-force) -> tests.yaml on M' (exactly 1, green)
        | user's "publish run" word (G5)
U4 ---------------------------------------------------------------------->  dispatch release.yaml from custom_build, dry_run NOT ticked
                                                                           compare -> tests.yaml gate -> tag-absent gate -> gh release create v1.7.0_gg9 --target M'
A  read-only GETs: release, tag ref type, asset, run steps
U5a --------------------------------------------------------------------->  git push origin refs/tags/pre-v1.7.0_gg9 (by name, after M''s run finished)
U5b --------------------------------------------------------------------->  git push origin --delete refs/heads/sync/v1.7.0
```

### Recommended file layout (all under `.planning/phases/51-review-release-publication/` unless noted)
```
51-COMMAND-EVIDENCE.md, 51-evidence-check.py (copy of 49-), 51-testcase-status.py, 51-allowlist-check.py, 51-review-check.py (--max-rounds), 51-doc-check.py, 51-hygiene-check.py, 51-id-scan.py
51-REVIEW.md, 51-REVIEW-DISPOSITION.md       # heading rule: ### <CR|BL|WR|IN>-NN: <title>
51-MERGE-MESSAGE.txt, 51-APPROVAL-BUNDLE.md, 51-USER-DISPATCH-{1..4}-*.md, 51-ORCHESTRATOR-RUNBOOK.md, 51-RELEASE-RECORD.md (after U4)
.planning/scripts/confluent-archive-allowlist-v1.7.0_gg9.txt   # written last; name fixed by release.yaml
```

### Pattern 1: Publish by merge SHA, never by checking out `custom_build`
**What:** build `M'` in a detached throwaway worktree created from `3f09b98d` (not from local `custom_build`, stale at `3a3a15a9`). `M'` has parents `3f09b98d` and `X0` and `tree(M') == tree(X0)`; it is a real merge of an ancestor, so its SHA differs from `X0`, which keeps `tests.yaml`'s SHA-keyed group from cancelling the scratch run [VERIFIED: .github/workflows/tests.yaml:32-33, quoted: `group: ${{ github.workflow }}-${{ github.event_name == 'pull_request' && github.event.number || github.sha }}` and `cancel-in-progress: true`]. gg8 precedent subject: `Merge sync/v1.7.0: release v1.7.0_gg8` [VERIFIED: `git log -1 3f09b98d`]; use `Merge sync/v1.7.0: release v1.7.0_gg9` with `git merge -F` and the attribution trailer as the last line.
**Merge command shape (gg8 E-25, read):** `git --attr-source="$(git hash-object -t tree /dev/null)" merge --no-ff -F <msg> <X0>` inside the detached worktree. The `gradlew.bat` trap (`*.bat text eol=crlf` in `.gitattributes`, read) makes a fresh worktree list ` M gradlew.bat`; gg8's rehearsal measured `d0_gradlew_bat_trap: no`. Re-measure on `D`, do not assume.

### Pattern 2: The merge-in on the working branch (Plan 1, first change)
```bash
git fetch origin                                              # read-only recheck first
git merge-tree --write-tree origin/custom_build HEAD          # exit 0; tree == $(git rev-parse 'HEAD^{tree}')
git --attr-source="$(git hash-object -t tree /dev/null)" merge --no-ff -F <msg file> origin/custom_build   # message ends with the Co-Authored-By trailer
git diff --quiet HEAD^1 HEAD && echo tree-equals-first-parent
git merge-base --is-ancestor origin/custom_build HEAD && echo ancestor
git rev-list --left-right --count origin/custom_build...HEAD  # expect 0 <right>
git tag pre-v1.7.0_gg9 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e   # local, lightweight, after the merge
```
`.planning/state.json` is modified in the working tree (measured: ` M .planning/state.json`); a merge that changes no file does not touch it. Never stage it. A merge, never a rebase and never a force push (ROADMAP criterion 1).

### Pattern 3: Allow-list as a derived artifact (Section 4.4)
### Pattern 4: User handoff document shape
Status; what you decide; numbered pre-checks each with an expected value; the exact command; expected result; fields to report; if it fails; clean-up; a "Resume (for the orchestrator)" block that records the user's word verbatim with who received it. Evidence ids for the tail continue from the next free number; a failed record is never edited, a re-run is a new number. [CITED: gg8 `49-USER-DISPATCH-1-SCRATCH-DRYRUN.md`, `49-ORCHESTRATOR-RUNBOOK.md` read this session]

### Anti-Patterns to Avoid
- **Rebasing or force-pushing to absorb `origin/custom_build`.** Forbidden by criterion 1 and the User-Owned Gates. The merge is a plain merge commit.
- **Hand-pushing `v1.7.0_gg9`, or creating it locally.** `Check the release tag is absent` refuses to publish over it; only `pre-v1.7.0_gg9` is pushed by hand [VERIFIED: gg8 E-27/E-28 read; release.yaml tag-absent gate].
- **Writing the allow-list before the tree is final, or copying the gg8 list.** The gg8 list has 17 rows (the six gg8 `src/main` files and their inner classes); copied, almost every row is `STALE-ROW`.
- **Treating a green dry run as proof of the publish step.** The dry run skips `Publish release` (E-24 `steps_skipped: Publish release`).
- **Re-running or re-pushing to turn a run green** without the user's answer.
- **Using local `custom_build` as a merge base or checkout** (stale `3a3a15a9`, measured).
- **Pushing the tag `pre-v1.7.0_gg9` onto a SHA whose branch run is still going** (same-SHA concurrency group cancels the branch run, Phase 11 memory). Here the tag names `3f09b98d`, which has a finished green run, but push it only after `M'`'s run finished anyway.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Version bump with anchors row | `sed` on `VERSION` and the anchors file | `python3 -I .github/scripts/bump_version.py gg` | Stages both writes, refuses a mismatched row, restores on failure |
| Baseline tag choice | A hard-coded `v1.7.0_gg8` | the `baseline_tag.py` pipe on the commit being built | Same code the workflow runs; it is the thing that goes wrong (loud item 2) |
| Archive compare | `diff`, `unzip` trees | `compare_confluent_archives.py` | Reads in memory, escapes log-forging names, refuses catch-all rows |
| JUnit totals and named skips | ad hoc XML reading | `51-evidence-check.py junit/skips/failed` and `51-testcase-status.py` | The 18 named skips are checked by name (`OK skips: named=7 state_mismatch_cases=11 unexpected=0`) |
| Per-testcase #870 pin count | grep of console output | `51-testcase-status.py dump` then `count ... .DebeziumRecordConvertorTest PASS --name-contains ...` (names are display names, see Section 4.2) | Counts testcases by classname and status from the XML |
| Gate-day date check | eyeballing | `date -u +%F` against `head -1 CHANGELOG.md` | The heading date was wrong in gg6 and gg7 |
| Review attestation | trusting the review file | `51-review-check.py agents --expect-ids` with the `agentId`s the orchestrator got from the Agent tool | An executor's inline review does not count |

**Key insight:** every number in FORK-DELTA must come from a command the planner can name; the gg8 review found 32 findings in 5 rounds, almost all scope or label errors in prose. For gg9 the prose surface is small (a CHANGELOG section, two FORK-DELTA paragraphs, a table), so build the numbers first from commands, then write.

## Runtime State Inventory

Not a rename or migration phase, but the version string has places that must agree (measured: `VERSION` reads `v1.7.0_gg8`; `build.gradle.kts` reads it with `file("VERSION")`):

| Category | Items Found | Action Required |
|----------|-------------|------------------|
| Source of truth | `VERSION` = `v1.7.0_gg8`; the only `VERSION` anchors row is `VERSION	v1.7.0_gg8	1	BLD-07` (file line 41, measured with `grep -P '^VERSION\t'`) | `bump_version.py gg`, one commit holding exactly those two files |
| Generated | `build/generated/sources/version/java/main/.../Version.java` is an `outputs`-only task (gg8 research read `build.gradle.kts` 505-510): a build after editing `VERSION` keeps the stale constant | `env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain clean generateVersionFile`, then `grep -n ARTIFACT_VERSION .../Version.java` must show `"v1.7.0_gg9"`. FORK-DELTA row 75 and the "Two release-identity traps" paragraph say the same |
| Inlined by javac | `ClickHouseHelperClient.CONNECT_CLIENT_NAME` (line 114: `"clickhouse-kafka-connect/" + Version.ARTIFACT_VERSION`, used at lines 119 and 226, both before the nested `ClickHouseClientBuilder` at line 762) and `SinkTaskStatistics` line 180 (`buildMBeanName(connectorName, taskId, Version.ARTIFACT_VERSION)`) | archive rows (Section 4.4) |
| Archive | inner-jar `META-INF/MANIFEST.MF` `Implementation-Version` | one allow-list row |
| Documents | `docs/FORK-DELTA.md` line 75 (`VERSION` reads `v1.7.0_gg8`), `CHANGELOG.md` heading, released sections stay byte-identical | Section 2, loud item 5 |
| Origin / OS / secrets | no stored data, services, OS registrations or secrets carry the version; origin refs only (tag, release) | none |
| Test fixtures | tests use `v1.7.0_gg*` as literals only (gg8 E-02: four guard classes green on the bumped tree) | re-run the four guard classes after the bump |

## 1. The merge-in and the origin state (REL-03 first half), measured

| Item | Reading |
|------|---------|
| `git fetch origin` result | no output beyond the fetch; `origin/custom_build` = `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e` |
| `git rev-list --left-right --count origin/custom_build...sync/v1.7.0` | `1	53` (record this line verbatim in the evidence, per the task) |
| Left commit | `3f09b98d` only (`git rev-list origin/custom_build ^sync/v1.7.0`) |
| Merge base | `3d832375` (`docs(49-05): record the user's answers to the bundle ...`, the gg8 pushed head X0) |
| What the merge brings in | one commit, zero files: `tree(3f09b98d) == tree(3d832375) == ee977daf...`; `git merge-tree --write-tree` exit 0, result tree equals `HEAD^{tree}` |
| After the merge (probe) | left/right `0	54`; `is-ancestor` succeeds; baseline pipe for `v1.7.0_gg9` prints `v1.7.0_gg8` |
| Unpublished commits | `git rev-list --count HEAD --not --remotes=origin` = 53 today; 54 after the merge-in plus every Phase 51 commit. Publishing the scratch branch publishes all of them, `.planning` history included, and deleting the branch later does not unpublish them; the bundle must print the live count |
| origin heads / tags | heads `custom_build`, `main` (`bec167d8`); no `sync/*`, no `scratch/*`; tags `v1.7.0_gg8` -> `3f09b98d`, `pre-v1.7.0_gg8` -> `9483476322e0d331e81c5b92ac266a18f0f01450`; no `v1.7.0_gg9*`, no `pre-v1.7.0_gg9*` (`git tag -l` locally prints nothing; run the `ls-remote` in the recheck) |
| GitHub | `custom_build` `protected: false` (the protection is the GSD rule); no open PR on origin; release `v1.7.0_gg8` id `436945557` by `github-actions[bot]` |
| Local refs | local `custom_build` = `3a3a15a9` (stale, never use); one worktree (the repo); `git status`: only ` M .planning/state.json` |

What to do if the pre-push recheck shows movement (contingency C-1): the merge-in is repeated (never a rebase), the landed lines are checked against `fork-anchors.txt` (a Dependabot merge can bump an anchored line, memory note), `.planning/scripts/fork-anchor-exemptions.txt` is the existing SHA-pinned exemption mechanism (read in FORK-DELTA last paragraph), the gates are re-run, the approval is void and asked again.

## 2. VERSION bump, CHANGELOG, and the dated heading (REL-01)

**Invocation (read, `.github/scripts/bump_version.py`):** `python3 -I .github/scripts/bump_version.py gg` from the repository root. It prints the new version as the only stdout line, edits exactly `VERSION` and the pattern field of the one `VERSION` row of `.planning/scripts/fork-anchors.txt`, and refuses (exit 1) on a mismatched or missing row. Measured on scratch copies: `v1.7.0_gg9`, exit 0. **One commit** holding exactly `VERSION` and `.planning/scripts/fork-anchors.txt` (the shape `increment-version.yml` commits), so invariant 3 of the tail gate sees the row move in the commit that moves the file. The mirror must still read `rows=225 bad=0` (the bump adds no row; Phase 50 E-10 `anchors_mirror: rows=225 bad=0`).

**Bump timing:** after the merge-in (so the baseline pipe reads `v1.7.0_gg8`), before the CHANGELOG and FORK-DELTA wording that names the new version. Guard classes to run Docker-free after the bump: `BumpVersionScriptUnitTest` (52 cases at gg8), `BaselineTagScriptUnitTest` (19), `MBeanNameUnitTest` (11), `ClientEndpointAndOptionsPinUnitTest` (5) [gg8 E-02, read].

**CHANGELOG (read, `CHANGELOG.md` lines 1-38):** the section exists under `# 1.7.0_gg9, Unreleased` with an intro paragraph, `## Bug Fixes` (two bullets: the #870 MySQL `_version` rule with its rollback consequence and "Pinned by `DebeziumRecordConvertorTest`"; the `close(partitions)` `finally` with "Pinned by `ClickHouseSinkTaskStopUnitTest`") and `## Improvements` (the help-text bullet, "Pinned by `InsertTimeoutHelpTextPinUnitTest`"). Criterion 2 requires the section to list all three and no bullet to claim more than its pin proves. What the pins prove, for the reviewer brief: `DebeziumRecordConvertorTest` has 15 #870-related cases (names read from the Phase 50 gate XML, timestamp `2026-11-07T18:50:35Z`: the cases whose display name starts `MySQL _version`, `unparseable file` or `PostgreSQL lsn wins over MySQL`), covering rotation with GTIDs off, snapshot-to-stream, file null, file field absent, unparseable names, out-of-range values, the maximum packed value, and the Postgres `lsn` priority. They do **not** pin the rollback sentence ("after a rollback of the jar later events lose to rows written with a `_version` at or above 2^40") or the failover sentence; both are derived from the code and are worded as consequences, which a reviewer should confirm are not labelled as pinned. The gg9 section has no release-identity bullet (gg8 had one: JMX `version=` and the client name read the new version); add one only if the reviewer or the planner wants parity, worded as read from the code.

**Heading date:** CHANGELOG line 1 must carry the UTC merge date and is `Unreleased` until the DATE commit. gg8 pattern (E-22): a one-line commit, `numstat` exactly `1	1	CHANGELOG.md`, rest of file identical (`tail -n +2` of both), identifier scan `ids: hits=0`, made **after** the documents freeze and **before** U1, on the push day the user names; `date -u +%F` at that moment must equal the day. Today is 2026-11-07 (`date -u` reads 20:1x Z at research time); the review rounds and the gates take hours (gg8: rounds plus gates crossed a day boundary in neither direction because the push was the same day; gg6 and gg7 both published a day early and the user kept the date). Contingency C-7 stays: a push that slips past 00:00 UTC makes a second date commit, a new `X0`, a new U1 and U2, each on a new word. No test, workflow or build script reads `CHANGELOG.md` content (measured: the only `CHANGELOG` hits in `src/test`, `src/testFixtures`, `.github`, `build.gradle.kts` are comments and `.github/pull_request_template.md`).

**FORK-DELTA final pass:** see loud item 5 for the exact places. Rule carried from Phase 50 decision A-6: gg9 wording stays true after the push (no "not yet published", no own SHA) and the measured numbers are taken on the release tip once. Identifier rule (Phase 50 A-1): the five reworded paragraphs carry no planning identifier and no new identifier may be added; run `51-id-scan.py <base> docs/FORK-DELTA.md` and `... CHANGELOG.md` (current `HEAD` readings at Phase 50: FORK-DELTA `hits=660`, CHANGELOG `hits=0`, measured by the gate in E-10). Do not touch the `.planning/phases/45..47` evidence paths in FORK-DELTA (milestone-close item). Line 317 is left as written (A-7).

## 3. REV-01: how the fresh review runs

- **Who and when:** the orchestrator spawns a fresh `gsd-code-reviewer` (agent definition present at `~/.claude/agents/gsd-code-reviewer.md`, measured) per round, after Plan 1's documents and the bump exist and before the allow-list, the gates, the bundle and any push. An executor's inline review does not count (Phases 15, 24 and gg8: executors have no Agent tool). Record each reviewer's `agentId` from the Agent tool result in the round section and in the evidence; gate it with `51-review-check.py agents --expect-ids <ids>` (gg8 E-09 shape).
- **What the reviewer must read (name them in the round 1 prompt):** the diff `git diff 3f09b98d HEAD` over: `src/main/java/.../data/convert/DebeziumRecordConvertor.java`, `.../sink/ClickHouseSinkConfig.java` (the help-text string only), `.../sink/ClickHouseSinkTask.java` (`close(partitions)`); `src/test/.../DebeziumRecordConvertorTest.java`, `ClickHouseSinkTaskStopUnitTest.java`, `InsertTimeoutHelpTextPinUnitTest.java`; `CHANGELOG.md` (the `1.7.0_gg9` section, and released sections byte-identical to `git show v1.7.0_gg8:CHANGELOG.md`); `docs/FORK-DELTA.md`; `VERSION`; `.planning/scripts/fork-anchors.txt` (new rows and the count 1 to 2). Plus commit `315f5de1` (WR-20 and WR-21 in `docs/ROLLOUT-v1.7.0_gg8.md`, read with the gg8 `49-REVIEW.md` text of those two findings, which this session read: WR-20 attributes the "not measured" JSON-route residual to the `1.7.0_gg4` to `1.7.0_gg6` changelog sections, WR-21 adds the unconditional-dedup caveat to row T9). The reviewer confirms those two edits are accurate for the gg8 jar and notes that WR-21's clause is superseded by the gg9 help text.
- **Deliberate, tell the reviewer so it is not filed as new:** the Phase 50 deferred findings WR-01 (dedup wording on ClickHouse Cloud `SharedMergeTree`, re-open trigger: a Cloud measurement or report), WR-02 (660 remaining planning-identifier hits outside the five paragraphs, decision A-1), WR-03 (both-throw case of `close(partitions)` not pinned, decision A-3, the `keepFirst` backlog); the gg8 note and the earlier notes are history and are not re-edited; no gg9 operator note exists by the user's decision; the CHANGELOG heading date rule; `pre-v1.7.0_gg9` meaning (published gg8 merge).
- **Mandated confirmations, one verdict each (`## Mandated confirmations (REV-01)`):** each CHANGELOG bullet against its pin (no bullet stronger than the test); `_version` rule arithmetic against `extractMySqlBinlogVersion` and the range guards (2^24 file sequence, 2^40 position, constants `BINLOG_POS_BITS = 40`); the fallback order claim (PostgreSQL `lsn` first, then GTID, then `source.pos`, then SQL Server, then 0); the `close(partitions)` claim (strategy `close` in `finally`, removal exception reaches the caller, both-throw not pinned); the help-text claims against `QueryIdentifier.getDeduplicationToken` and `Processing.doLogic`; FORK-DELTA numbers against fresh `git diff --shortstat` and the recount; FORK-DELTA stale rows (line 75, 145, 206, the raw-numbers table and commands, the gg9 paragraph); released CHANGELOG sections byte-identical; no host, connector or planning identifier in published text; the heading date.
- **Heading rule (recurring failure, Phases 15, 24, 44, 49):** every finding under `### <CR|BL|WR|IN>-NN: <title>`, never deeper; each round ends `round: <n> findings: <k>`; frontmatter totals equal the finding headings; IDs continue per prefix (the gg9 review is a new file, so numbering restarts at 01 in `51-REVIEW.md`); spell this out in every appending round's prompt. Memory: when a later review round overwrites an existing REVIEW.md, tell the reviewer to carry standing findings forward with verbatim headings.
- **Round rules:** rounds repeat until one finds nothing; at most three unless the user authorises more (ROADMAP: a fourth review round is a User-Owned Gate). gg8 ran 5 rounds (15, 6, 5, 4, 2 findings; the user authorised rounds 4 and 5 and then accepted the last two fixes unreviewed, which is exactly why `315f5de1` is on this phase's reading list); gg7 ran 5; gg6 needed 12. Plan for the question after round 3. Give `51-review-check.py` the `--max-rounds` option from the start (the gg6 copy was edited seven times; the gg8 copy has it).
- **Reviewer fix text is checked, not applied:** eleven proposed fixes were wrong or too strong in gg8 (E-09 `fix_reproof_method`), eight in gg6, one in gg7. Verify every key, query, command and scope claim against code and git before applying a fix.
- **Disposition rules:** `51-REVIEW-DISPOSITION.md`, one row per finding, `open: 0`; a fixed row starts with a SHA of this phase; a deferred row carries reason, owner and re-open trigger (Phase 50's `50-REVIEW-DISPOSITION.md` is the shape); run the disposition step from the extracted bash fence of `~/.claude/gsd-core/workflows/execute-phase/steps/code-review-disposition.md` with `PHASE_DIR` and `PHASE_NUMBER=51` (memory note; the file was not opened this session).
- **Gap-closure rule (ROADMAP criterion 3 and the phase note):** a finding whose fix needs a change in `src/`, a test, `build.gradle.kts`, `gradle/` or `.github/` is **not fixed in this phase**. It goes back to Phase 50 as gap closure: record the finding with the disposition "returned to Phase 50 as gap closure", stop the release path, let Phase 50 gap-close it (which may add a code commit, new pins and new anchors rows), and re-run Phase 51 Plans 1 (numbers), 2 (re-review of the changed lines) and 3 (everything) on the new tree. A finding fixable by a document change (CHANGELOG, FORK-DELTA, the gg8 note) is fixed here, before the freeze. The user may instead defer a finding with reason, owner and re-open trigger (Phase 50's WR-01..03 precedent).

## 4. Live gates on the frozen tip (REL-02)

### 4.1 Order, one job at a time
`./gradlew --stop; sysctl vm.swapusage` -> `clean generateVersionFile` check (Plan 1) -> allow-list builds (two `createConfluentArchive` runs in `/tmp` exports, each with its own wrapper) -> `testUnit` with Docker unreachable -> `test --rerun` on `latest` x V2 -> `integrationTest` -> tail gate (git-only, run alone). Never overlap two Gradle jobs or a Gradle job with the tail gate (Phase 50's self-test and Gradle overlapped and read only git objects, but the colima forwarder race and swap pressure make timing noise; gg8 ran the tail gate alone, about 15 minutes at swap near 94 %).

### 4.2 Commands and expected values (re-measure, do not copy)
```bash
DOCKER_HOST=unix:///nonexistent.sock env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain testUnit --rerun          # expect 2352 tests, 0 failures, 2 skipped (Phase 50 E-09, measured at bffaf2ad)
rm -rf build/test-results/test
CLICKHOUSE_VERSION=latest CLIENT_VERSION=V2 env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain test --rerun       # expect 2955 tests, 0 failures, 18 skipped, `OK skips: named=7 state_mismatch_cases=11 unexpected=0`
docker run --rm --entrypoint clickhouse clickhouse/clickhouse-server:latest local --query 'SELECT version()'                  # 26.10.3.7 at Phase 50
docker image inspect --format '{{index .RepoDigests 0}}' clickhouse/clickhouse-server:latest                                  # sha256:739e099a...b1ce before and after
CLICKHOUSE_VERSION=latest CLIENT_VERSION=V2 env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain integrationTest    # see 4.3
python3 -I 51-evidence-check.py anchors .planning/scripts/fork-anchors.txt --rows 225                                          # expect rows=225 bad=0
```
- The totals are Phase 50 measurements on the same tree outside `.planning`, `VERSION` and docs (E-09: `gate_testunit_tests: 2352`, `gate_testunit_skipped: 2`, `gate_suite_tests: 2955`, `gate_suite_skipped: 18`, `gate_skips: OK skips: named=7 state_mismatch_cases=11 unexpected=0`, `clickhouse_version: 26.10.3.7`, digest `sha256:739e099abd1157390960a59e4532d21781d8fde57e6e4151cb920ea02c30b1ce`). The bump and docs add no test, so the same totals are expected; any other count is a finding.
- **"Cache-busted"** means `--rerun` plus `rm -rf build/test-results/test` before the run (Phase 50 recipe). `latest` has not drifted: Docker Hub's `latest` digest read now is `sha256:739e099abd1157390960a59e4532d21781d8fde57e6e4151cb920ea02c30b1ce`, equal to the local image (created 2026-10-26T00:06:54Z; Hub `last_updated` 2026-10-26T00:08:26Z, both measured). Read the digest before and after the suite anyway.
- **"#870 pins among the passing cases":** dump the XML with `51-testcase-status.py dump <xml dir> <out.tsv>` and count `.DebeziumRecordConvertorTest PASS` (37 at Phase 50) and the 15 #870 cases by name prefix. The XML `name` attribute is the `@DisplayName`, not the method name (measured: e.g. `MySQL _version stays monotonic across a binlog rotation with GTIDs off (upstream #870)` and `unparseable file "binlog.abc" falls back to GTID then pos`), so the helper's `--name-contains` needs the display text. Also list the `close(partitions)` pins (`ClickHouseSinkTaskStopUnitTest`, 14 cases) and the help-text pins (`InsertTimeoutHelpTextPinUnitTest`, 32 cases) as in E-09.

### 4.3 `integrationTest`
- **What it is (read):** `integrationTest` is a `JvmTestSuite` (`build.gradle.kts` lines 171-200) that `dependsOn("prepareConfluentArchive")`, has `outputs.upToDateWhen { false }`, and runs with JaCoCo disabled (`tasks.named<Test>("integrationTest")` at line 389). It starts a Kafka + Connect worker stack from the connector archive in Docker (colima `vz`), plus ClickHouse. Sources: `ExactlyOnceTest`, `ClickHouseCloudTest`, `ClickHouseSinkConnectorIntegrationTest` under `src/integrationTest/java/com/clickhouse/kafka/connect/sink/`. `ClickHouseCloudTest` skips without the `clickhouse.cloud.*` system properties (AGENTS.md; unverified here).
- **Prior measurements (read):** the whole task, no filter, on `latest` x V2 at Phase 31: `55 tests, 54 succeeded, 0 failed, 1 skipped`, `BUILD SUCCESSFUL in 29m 26s` (31-06-SUMMARY E-18); cold-equivalent wall 36 min (nightly timeouts derived from it); gg7 re-run of `ClickHouseSinkConnectorIntegrationTest` alone: 55 passed, `BUILD SUCCESSFUL in 30m 52s` with `-PjavaVersion=21 --rerun-tasks` (gg7 E-22). Budget about 30 to 40 minutes of wall time, Docker busy, nothing else running. Expect `55 tests` with the same one skip (the cloud class), as an expectation to be measured, not a gate value.
- **The archive inside the Connect image must be the frozen tip's.** Because `generateVersionFile` is outputs-only, run `clean generateVersionFile` once after the bump (Plan 1) and do the live gates from that build state; if a later step re-bumps or switches branches, `clean` again, or the connector in the image carries a stale `Version.ARTIFACT_VERSION`. The tip archive for the allow-list is built in a separate export, so it is unaffected.
- **JVM trap (read):** gg7's first attempt ended in 16 seconds because the default OpenJ9 17 test JVM "could not load class version 65" (E-22 `first_attempt`), and the gg7 gates then ran with `-PjavaVersion=21`; gg8's and Phase 50's `testUnit` and `test` ran on the default toolchain (`gate_java: default toolchain (OpenJ9 semeru-17.0.9)`, no crash). Whether the default JVM can run `integrationTest` today is unknown [ASSUMED]. Run once on the default toolchain; if it fails in seconds with a class-version error, record it as the environment result, re-run with `-PjavaVersion=21` and record both. The JVM choice is a user-judgement item at the bundle (the gg7 bundle asked it). The `-PjavaVersion` property is read at `build.gradle.kts` line 235.
- **If a failure appears:** REL-02 allows "each failure attributed with evidence". Attribute by reading the XML (`51-evidence-check.py failed`) and the Connect worker logs, separate environment races (colima port forwarder, swap pressure, OpenJ9 crash) from product failures, and never re-run silently: record both runs. A genuine product failure returns to Phase 50 as gap closure.

### 4.4 The allow-list, generated last
**What the gate is (read, `release.yaml`):** `Select the baseline tag` builds `allowlist=".planning/scripts/confluent-archive-allowlist-${RELEASE_VERSION}.txt"` and fails if the file is absent; `Build the baseline archive from the previous tag` adds a detached worktree at `refs/tags/${BASELINE_TAG}` and builds it with that tag's own wrapper; `Compare the archive with the previous release` runs `python3 -I .github/scripts/compare_confluent_archives.py "$BASELINE_ARCHIVE" "$ARCHIVE" "$ALLOWLIST"` and fails the job on a non-zero status. Format: `glob<TAB>reason`, non-empty reason, no glob that is only stars, none starting `*`, `?` or `[`; the first comment line must name `.github/scripts/compare_confluent_archives.py` (gg8 file header, read).
**Recipe (gg8 E-11, read):** `git archive v1.7.0_gg8 | tar -x -C <new empty dir>/final-base-src` and `git archive HEAD | tar -x -C <new empty dir>/final-tip-src` (separate fresh directories; run Python that reads them with `-I`); `env -u TESTCONTAINERS_HOST_OVERRIDE ./gradlew --console=plain createConfluentArchive` in each export with its own wrapper, one after the other (the `verifyConfluentArchive:` line must print); compare with a comment-only list to obtain the full `UNALLOWED` set; derive the rows by owner; write the file; re-run (exit 0, `RESULT: PASS`, no `STALE-ROW`); three mutations (stale row -> `STALE-ROW` exit 1, a deleted row -> `UNALLOWED` exit 1, a leading-wildcard row -> exit 2); `51-allowlist-check.py rows` and `cover`; then Docker-free `testUnit --tests '*CompareConfluentArchivesScriptUnitTest' --tests '*ReleaseWorkflowGuardUnitTest' --tests '*AllowListWildcardRuleUnitTest'` (58, 38 and 14 cases at gg8) which load every shipped list including the new one. Commit exactly the one file.
**Projection (derived; no archive was built, by instruction):** the archive inputs that differ between the gg8 tag and the tip are three `src/main` files (`git diff --name-only v1.7.0_gg8 HEAD -- src/main README.md LICENSE config` lists exactly `ClickHouseSinkConfig.java`, `ClickHouseSinkTask.java`, `DebeziumRecordConvertor.java`, measured) plus the release identity from the `VERSION` bump. `DebeziumRecordConvertor` declares one class and no nested class (`grep -n 'class '` finds only line 47), so no inner-class rows. The identity rows: `Version.class` (generated constant), `SinkTaskStatistics.class` (inlined constant, `SinkTaskStatistics.java:180`), `ClickHouseHelperClient.class` (inlined `CONNECT_CLIENT_NAME`, outer class only), and the inner-jar `META-INF/MANIFEST.MF` (`Implementation-Version`). **Projected: 7 exact rows, no wildcard:** `META-INF/MANIFEST.MF`, `com/clickhouse/kafka/connect/sink/ClickHouseSinkConfig.class`, `.../sink/ClickHouseSinkTask.class`, `.../sink/Version.class`, `.../sink/data/convert/DebeziumRecordConvertor.class`, `.../sink/db/helper/ClickHouseHelperClient.class`, `.../util/jmx/SinkTaskStatistics.class`; projected totals `files-a 7515 files-b 7515 only-a 0 only-b 0 changed 7 same 7508` (gg8's `files-b` was 7515, and gg9 adds no class file). Treat 7 as an expectation to be measured, as gg8's 12 -> 14 -> 17 was; any other count is a finding, and regenerate rather than patch. The gg8 allow-list stays unedited (its tag copy); `CompareConfluentArchivesScriptUnitTest.everyShippedAllowListStillLoads` and `AllowListWildcardRuleUnitTest` load every list under `.planning/scripts`, so the new file must be well-formed from its first commit. No test requires a list for the current `VERSION` (gg8 research measured it), so `testUnit` stays green between the bump and the list commit.
**Hazards:** the allow-list is valid for exactly one tree: any later change to `src`, `build.gradle.kts`, `gradle`, `README.md`, `LICENSE`, `config` or `VERSION` moves the archive and turns a row into `STALE-ROW`. `README.md` is the only repository document inside the archive; Phase 51 must not edit it. Local rebuilds differ from the runner's asset by a few bytes (gg8: 13572233 local versus 13572306 on the runner; the gg7 asset differed from a local rebuild in six classes because the compilers differ); both sides of the runner compare are built on the same runner, so the compare decides, not a size.

### 4.5 Known traps (from Phase 50 E-01, Phase 49 and the memory notes)
- **Colima port-forwarder hang:** `UnvettedRetriableCodesWarnUnitTest.closedPort()` binds port 0, closes it, and hands that port to a connector start; the colima ssh forwarder can be listening on that port by then and never answer, so the Gradle worker hangs on a socket read. Seen in Phase 50 E-01 (hung more than nine minutes; `BUILD FAILED in 12m 39s` after a manual kill; attempt 2 green in 3 min 13 s). Rule: a hung worker of that class is killed by hand, re-run once and both runs recorded. It hit `test`, not `testUnit` (the suite attempt), so it can recur on the one `test` run here.
- **OpenJ9 Mockito crash:** `./gradlew test` exit 255 with no XML for the crashed fork, an ~8 GB `core.*.dmp` and `javacore.*` in the repo root; read the `javacore`, delete the dump files by name (never `git clean`), `./gradlew --stop`, re-run once, record both; if it recurs use `-PjavaVersion=21`. Swap now: `vm.swapusage: total = 32768.00M used = 31407.56M free = 1360.44M` (about 96 %, measured), so the risk is live.
- **`env -u TESTCONTAINERS_HOST_OVERRIDE`** before every Gradle call (measured: this shell exports `TESTCONTAINERS_HOST_OVERRIDE` as a two-line string). **Colima profile:** `colima status -p vz` / `colima list`; never a bare `colima start` (measured: the `default` profile is `Stopped`, `vz` `Running`).
- **`latest` drift:** a red full suite on unchanged code, check the image date and digest first (Phase 11 memory: 26.9 changed compression and broke client 0.9.6).
- **Do not run `spotlessApply` or `spotlessCheck`** as a gate (46 pre-existing violations).

## 5. Publication sequence for REL-03 (the gg8 recipe, with what changed)

| # | Who | Step | Gate / precondition |
|---|-----|------|---------------------|
| 0 | O | read-only recheck block (below) | none |
| 1 | O/E | Plans 1 to 4 locally; nothing pushed | executors never run a step below |
| 2 | O | approval bundle presented verbatim | **G3: the user's direct "go"**, recorded verbatim with who received it; a relayed "go" is refused. Authorises U1 only (gg8 arrangement: one step per word) |
| 3 | O | **DATE:** one-line CHANGELOG heading commit | on the push day; numstat `1	1`; before U1 |
| 4 | O (or user) | **U1:** `X0=$(git rev-parse sync/v1.7.0)`; freeze checks; `git push origin "${X0}:refs/heads/sync/v1.7.0"` (brace the variable: zsh `:r`); wait for **exactly one** green `tests.yaml` run (poll `gh run list ... --commit "${X0}"` in a bounded loop; no `timeout` binary) | **A push of any branch.** Publishes all unpublished commits (54 plus this phase's), deleting the branch later does not unpublish them |
| 5 | O (or user) | **U2 (optional, its own word G3b):** `gh workflow run release.yaml -R ne1r0n/clickhouse-kafka-connect --ref sync/v1.7.0 -f dry_run=true`; read run id, `headSha == X0`, notices `Baseline: v1.7.0_gg9 is compared with v1.7.0_gg8 under .planning/scripts/confluent-archive-allowlist-v1.7.0_gg9.txt`, `Archive compare: exit 0, 0 unallowed, 0 stale rows`, artifact last line `RESULT: PASS`, no draft or tag left | baseline must read `v1.7.0_gg8` |
| 6 | O | the user's own direct "publish" (G4); recheck origin still `3f09b98d`, date versus heading, upstream | authorises building `M'` and its push only |
| 7 | O | build `M'` detached: `git worktree add --detach <new dir>/cb 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e`; in it `git --attr-source="$(git hash-object -t tree /dev/null)" merge --no-ff -F <message file> <X0>`; `git update-ref refs/gsd/release-m-v1.7.0_gg9 "$M"`; checks: parents `3f09b98d` and `X0`, `git diff --quiet HEAD <X0>`, subject `Merge sync/v1.7.0: release v1.7.0_gg9`, `VERSION` reads `v1.7.0_gg9`, `.gsd-ws-arg` absent, rollback rehearsal on `M'` | tell the user `X0` and `M'`; `M'` exists only in this repository |
| 8 | O (or user) | **U3:** `git push origin "${M}:refs/heads/custom_build"` (no `--force`, `--tags`, `--all`, `--mirror`); origin must still be `3f09b98d` (a fast-forward); then `gh api "repos/ne1r0n/clickhouse-kafka-connect/actions/runs?head_sha=${M}" --jq '[.workflow_runs[] \| [.name, .path, .event, .conclusion]]'`: exactly one `tests.yaml` run, success, still one after 120 seconds, no `release.yaml` run | **The `--no-ff` merge into `custom_build` and its push** (REL-03) |
| 9 | O (or user) | **U4 (word G5):** dispatch `release.yaml` from `custom_build`, `dry_run` NOT ticked; run name must read `Release custom_build (publish)` | publish run creates tag `v1.7.0_gg9` and the release |
| 10 | O | read back, no word needed: release (id, `tag_name`, author, draft, assets with uploader), `git/ref/tags/v1.7.0_gg9` (lightweight, object type `commit`), the run's jobs (`Publish release` success), the notices; write `51-RELEASE-RECORD.md` | none |
| 11 | O (or user) | **U5a (word G6a):** `git push origin refs/tags/pre-v1.7.0_gg9` by name, after `M'`'s run finished; **U5b (word G6b):** `git push origin --delete refs/heads/sync/v1.7.0` | tag push and branch deletion are pushes: the user's word |
| 12 | O | final read-backs; optional local tail: `git fetch origin` and a no-change merge of `origin/custom_build` into `sync/v1.7.0` so the branch contains `M'` (never a rebase); `.planning` records written after `X0` stay local and unpushed | none |

**The recheck block (read-only; run at execution start, at the bundle, before DATE, U1, `M'`, U3, U4 and U5):**
```bash
git ls-remote origin refs/heads/custom_build                              # expect 3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e (M' after U3)
git rev-list --left-right --count origin/custom_build...sync/v1.7.0       # before the merge-in: 1 <right>; after: 0 <right>
git rev-list origin/custom_build --not sync/v1.7.0                        # before: only 3f09b98d; after: empty
git ls-remote --tags origin 'v1.7.0_gg9*' 'pre-v1.7.0_gg9*'               # expect empty (until U4 and U5a)
git ls-remote --heads origin 'sync/*' 'scratch/*'                         # expect empty (sync/v1.7.0 between U1 and U5b)
git ls-remote --tags --refs upstream 'v*' | tail -3                       # newest must still be v1.7.0
git ls-remote upstream refs/heads/main                                    # 83808df9a0993cf49b2ceaa4633c782e550c0180 unless upstream moved
for n in 861 855 854 788; do curl -s "https://api.github.com/repos/ClickHouse/clickhouse-kafka-connect/pulls/${n}" | python3 -I -c 'import json,sys;d=json.load(sys.stdin);print(d["number"],d["state"],d["merged"],d["head"]["sha"][:8])'; done
gh api 'repos/ne1r0n/clickhouse-kafka-connect/pulls?state=open&per_page=50' --jq '[.[] | "\(.number) \(.head.sha[0:8])"] | sort | join("; ")'   # quote the URL: zsh expands ?
```
What a result means: origin moved: push nothing, contingency C-1. An upstream tag past `v1.7.0` is put to the user (publish first or sync first). A merged upstream PR without a tag changes nothing for the release. A new open PR on origin means someone can still merge it: tell the user, and tell the user not to merge any PR on origin (Dependabot included) before `M'` lands.

**Workflow facts (read this session):** `tests.yaml` (`on: push: branches: ['**']`; concurrency group keyed by `github.sha` with `cancel-in-progress: true`; `timeout-minutes: 45`; ClickHouse `latest` with client V2 only; JDK 17 temurin) runs once on every branch push and not on a tag push; a tag pushed onto an already-pushed SHA joins the group and cancels the branch run. `release.yaml` (`run-name: Release ${{ github.ref_name }} (${{ (inputs.dry_run || github.ref != 'refs/heads/custom_build') && 'dry run' || 'publish' }})`; `workflow_dispatch` with boolean `dry_run`; any ref other than `custom_build` is always a dry run; concurrency `release-publish` or `release-dry-run-<run_id>`, `cancel-in-progress: false`): checkout `fetch-depth: 0`, read `VERSION` (must match `^v[0-9]+\.[0-9]+\.[0-9]+(_gg[0-9]+)?$`), build and verify the archive, select the baseline and require the allow-list, build the baseline archive from a detached worktree of the baseline tag, compare, upload the report, gate on a successful `tests.yaml` run for the SHA, tag-absent gate, publish with `gh release create`, or for a dry run a draft that is checked and deleted. `git diff v1.7.0_gg8 HEAD -- .github` is empty (measured), so both workflows are exactly the ones that ran for gg8 on 2026-11-06 (dry run 42280220884 and publish run 42284002519, both success).

**Timings seen at gg8 (read):** U1's `tests.yaml` run about 7 minutes (18:53:18Z to 19:00:10Z); dry run about 2.5 minutes; `tests.yaml` on `M'` about 6 minutes; publish run about 2 minutes. The whole tail is about an hour of wall time plus the user's response time.

**What changed since gg8:** baseline `v1.7.0_gg8`, allow-list about 7 rows (not 17), no operator note, no `docs/ROLLOUT-v1.7.0_gg9.md` rollback block to rehearse, no scratch-branch deletion (U6 dropped), `pre-v1.7.0_gg9` names the published tip (no retag), the Phase 49 research's "ROADMAP step 1 left count 0" correction applies unchanged (left count is 1 before the merge-in), `integrationTest` required, one `test` suite, and the baseline worktree build of the `v1.7.0_gg8` tag (its own wrapper, `VERSION` at the tag must read `v1.7.0_gg8`) is new on a runner: gg8's runs built the `v1.7.0_gg7` tag, so gg9's dry run is the first exercise of building the gg8 tag there.

**Rollback rehearsal without a note (discretion; recommend a small one):** gg9 publishes no rollback command block, so `49-rehearse.sh` (which extracts the block from `NOTE_PATH=docs/ROLLOUT-v1.7.0_gg8.md` and hard-codes `GG7`, `BRANCH=rollback-v1.7.0_gg8`, `pre-v1.7.0_gg8` and the allow-list path) cannot be reused unmodified. The Phase 16 rule is about commands published in a document; gg9's published text only says (CHANGELOG, FORK-DELTA) what a rollback to the gg8 tree gives back. A three-command rehearsal on the dry-run merge `D`/`M'` is enough and cheap: (1) `git merge --no-ff` of `X0` onto `3f09b98d` in a detached worktree exits 0 with tree equal to `X0`, (2) `git read-tree -u --reset pre-v1.7.0_gg9` plus a commit leaves a tree equal to the tag (`git diff --quiet HEAD pre-v1.7.0_gg9 && echo ok`) and `VERSION` reads `v1.7.0_gg8`, (3) `gradlew.bat` does not show in `git status` (the trap). If the planner prefers parity with gg8, adapt `49-rehearse.sh` by changing those constants and pointing `NOTE_PATH` at the gg8 note's rollback block with the tag names substituted; that is a larger change for no new published claim.

## 6. Orchestrator-inline versus executor, and the freeze rule

| Step | Runs as | Why |
|------|---------|-----|
| Recheck block, merge-in, `pre-v1.7.0_gg9`, bump commit, CHANGELOG, FORK-DELTA, number measurements | executor (Plan 1), Docker-free | local files and history on `sync/v1.7.0` (not the protected base) |
| Review rounds and disposition | **orchestrator only** (spawns the reviewer; executors may apply fixes and bookkeeping) | executors have no Agent tool; relayed or inline reviews do not count |
| Allow-list, `testUnit`, `test`, `integrationTest`, tail gate | executor (Plan 3), serial; orchestrator reads results | colima, Docker, swap; one job at a time |
| Dry-run merge `D`, rehearsal, approval bundle, handoff files, runbook | executor (Plan 4) | local, throwaway worktree |
| The approval question, DATE commit, U1, U2, build of `M'`, U3, U4, U5a, U5b, read-backs, release record | **orchestrator inline, on the user's own direct word for each exact step** | executors refuse relayed approvals; `custom_build` is the protected base; User-Owned Gates |
| `STATE.md` commits | orchestrator, after every plan | executors never stage it (memory) |

**Freeze rule (carry gg8's, state its gg9 cost).** From the commit that records the documents frozen (end of the review rounds) until the push, no path outside `.planning/` and no `.planning/scripts` path except the allow-list file may change, with one exception: line 1 of `CHANGELOG.md` in the DATE commit. Check before every origin step, for the SHA about to be pushed:
```bash
git diff --quiet <gated head> <SHA> -- . ':(exclude).planning' ':(exclude)CHANGELOG.md' && echo same-as-gated
git diff --numstat <last non-planning commit of the gate> <SHA> -- CHANGELOG.md     # 1 TAB 1 TAB CHANGELOG.md
git diff --quiet <gated head> <SHA> -- .planning/scripts && echo scripts-same-as-gated
```
Any other non-`.planning` change after the freeze (a review fix, a second date edit, a number correction) forces the re-gate: reviewer round with a fresh agent id and disposition, allow-list regenerated last, `testUnit`, `test`, `integrationTest`, the tail gate on the new explicit SHA, the rehearsal and a rewritten bundle; an approval given for the older head is void and is asked again. Cost measured or recorded: gg7 about 2.5 hours per trigger; gg8 gate wall times were suite 3 min 18 s and 3 min 15 s (E-13) and the tail gate about 15 minutes (E-12; the research probe over the longer gg9 range took about 21.5 minutes); gg9 adds `integrationTest` (about 30 to 36 minutes). A docs-only edit technically moves no test or archive input (measured: no test, workflow or script reads `CHANGELOG.md` or `docs/` content), so whether to re-run for a prose-only fix is a judgement call for the user, recorded in the evidence; a `VERSION`, `src` or `.planning/scripts` edit always re-runs.

**Contingencies (carried from gg8, adjusted):** C-1 `custom_build` moved (merge it in, check anchors, re-gate, ask again); C-2 a CI-only defect before the compare step (no re-dispatch; a gap, no `.github/` edit allowed without the user's exception); C-3 compare `UNALLOWED` or `STALE-ROW` on the runner (investigate against the artifact; a corrected list needs a new local gate and review of what changed); C-4 a red or not-exactly-one `tests.yaml` run on `X0` or `M'` (stop; the way back is forward-only, never a force-push); C-5 an accidental publish from the wrong ref (a dry run is harmless; a real publish is the user's to delete after the orchestrator reads the state); C-6 a failed publish run (read the state, the user chooses); C-7 the date mismatch (second date commit, new `X0`, new words); C-8 a hand-pushed `v1.7.0_gg9` (the tag gate refuses; the user deletes that tag only).

## 7. Helpers to copy and what to adjust (read this session: docstrings and a grep for gg8 constants)

The gg8 helpers live in `.planning/milestones/v1.7.0_gg8-phases/49-release-publication/` and Phase 50 ran several from there without copying (`49-id-scan.py`, `49-hygiene-check.py`). A grep of `49-evidence-check.py`, `49-testcase-status.py`, `49-allowlist-check.py`, `49-doc-check.py`, `49-hygiene-check.py`, `49-id-scan.py` and `49-path-check.py` for `gg8`, `gg7`, `218`, `2325`, `2928` and the gg7 merge SHA finds no hard-coded gg8 value, so those copy unchanged; pass the new numbers as arguments (`anchors ... --rows 225`). What differs:
- `49-review-check.py`: its docstring and the `rounds`/`disposition` checks name `49-REVIEW.md`, `49-REVIEW-DISPOSITION.md` and the `### 49-REVIEW <ID>: <title>` entries under `## Carried to the milestone close`; rename to 51 when copying and keep `--max-rounds N` (integer 1 to 12). A fourth round needs the user's word, so run with `--max-rounds 3` and raise it only on that word.
- `49-doc-check.py`: the `changelog` subcommand is specific to the gg6 section shape (`## Important Changes`, `## Improvements`, `## Known Issues`, `## Build and CI`, heading `# 1.7.0_gg6`) and does not fit the gg9 section (`## Bug Fixes`, `## Improvements`); do not use it for gg9. `links`, `shortstat` and `numbers FORKDELTA LABEL --wider "F I D" --narrow "F I D"` are generic: use `numbers` with the label `gg9` once the rows exist. A small CHANGELOG check for gg9 (heading text, released sections byte-identical to `git show v1.7.0_gg8:CHANGELOG.md`, no planning identifier, each bullet's `Pinned by` class exists) is a new, short check to write, or run the same facts as plain commands in the evidence.
- `49-rehearse.sh`: tied to the gg8 note, tag names and allow-list path; not reusable unmodified (Section 5, "Rollback rehearsal without a note"). `49-note-check.py` has no gg9 subject (no note).
- Evidence file: keep the gg8 shape (`### E-NN: title`, `Backs:`, an `sh` fence, a `text` fence of `key: value` lines, a UTC timestamp, a final `Verdict:` line); the helper accepts only `E-NN` headings, and a failed record is never edited.

## Common Pitfalls

### Pitfall 1: The runner picks the gg7 baseline
**What goes wrong:** the scratch dry run compares gg9 against gg7 and fails with about 120 `UNALLOWED` and a wall of `STALE-ROW`s, and the first impression is a bad allow-list. **Why:** tag `v1.7.0_gg8` is not merged into `sync/v1.7.0` (measured). **Avoid:** do the merge-in first; assert in Plan 1 that the baseline pipe prints `v1.7.0_gg8`; assert it again on `D` and `M'`. **Warning sign:** notice `Baseline: ... is compared with v1.7.0_gg7`.

### Pitfall 2: Retargeting the tail gate's `PRE_TAG`
**What goes wrong:** `PRE_TAG=pre-v1.7.0_gg9` fails invariant 0 on the old merge. **Avoid:** keep `pre-v1.7.0_gg8` (loud item 3).

### Pitfall 3: FORK-DELTA numbers copied from gg8 or from Phase 50's reading
**What goes wrong:** the src/main recount stays at 30/43/19 although `DebeziumRecordConvertor.java` now differs from upstream; a reviewer re-derives it and files a finding. **Avoid:** loud item 5; measure once on the release tip with a script, write tag-pair commands for `v1.7.0_gg9` (the tag does not exist until the publish run; use the sentence gg8 used: measured with `HEAD` on the release tip before the release workflow creates the tag).

### Pitfall 4: Allow-list copied or written early
**Avoid:** regenerate from the final tree in Plan 3 after the freeze; expect 7 and measure; run the three mutations.

### Pitfall 5: Overwriting history in the evidence
**Avoid:** failed entries are never edited; a re-run is a new `E-NN` (the evidence helper accepts only `E-NN` headings); keep the handoff-pending entries pending.

### Pitfall 6: Freeze-rule cost
**What goes wrong:** one late documentation or number fix re-opens the allow-list, three live gates, the tail gate and the rehearsal and voids the approval. **Avoid:** settle Open Questions 1 to 5 and the measure-versus-derive questions before the freeze; do the date edit before U1, not before the freeze; rehearse the FORK-DELTA numbers command set against the tip before writing prose.

### Pitfall 7: `latest` drift and OpenJ9 or forwarder crashes read as red tests
**Avoid:** read the image digest before and after, `SELECT version()`; a crash is exit 255 with no XML; a forwarder hang is a worker stuck in `UnvettedRetriableCodesWarnUnitTest`; record both runs.

### Pitfall 8: Overlapping Gradle jobs
**Avoid:** `testUnit`, `test`, `integrationTest`, the archive builds and the tail gate strictly one after another. Always `env -u TESTCONTAINERS_HOST_OVERRIDE`.

### Pitfall 9: Same SHA on two refs, or a tag push right after a branch push
**Avoid:** `M'` is a real merge so its SHA differs from `X0`; push `pre-v1.7.0_gg9` only after the branch run finished and by name.

### Pitfall 10: `origin/custom_build` moves under you
The user merges Dependabot PRs on origin directly (none are open now). Recheck before every U step; the bundle tells the user not to merge any PR before `M'` lands.

### Pitfall 11: Relayed approvals and notifications
Only the user's own message to the orchestrator counts, recorded verbatim; a task notification or another agent's summary is not an approval. gg8's user answered through the orchestrator's question tool and the orchestrator ran U1 to U5 on each exact word.

### Pitfall 12: Reviewer fixes applied unchecked; heading-rule drift
See Section 3. The gg8 review's WR-20 and WR-21 are themselves examples: a reviewer's Fix text copied into the note attributed a statement to the wrong changelog sections.

### Pitfall 13: Hygiene helper false positive on the plain word "stand"
`49-hygiene-check.py` flags the plain word "stand" in `.planning` text; use "hold". A `.planning` rewording is outside the freeze scope.

### Pitfall 14: The generated `Version.java` is stale after the bump
`generateVersionFile` is outputs-only. A gate run before `clean generateVersionFile` carries `v1.7.0_gg8` in `Version.class`, the JMX name and the client name inside the `integrationTest` Connect image.

## Code Examples

### Bump and baseline
```bash
python3 -I .github/scripts/bump_version.py gg                     # -> v1.7.0_gg9; edits VERSION and the VERSION anchors row
git add VERSION .planning/scripts/fork-anchors.txt && git commit -m "chore: bump VERSION to v1.7.0_gg9 through bump_version.py"   # message ends with the Co-Authored-By trailer
git tag --merged HEAD --list 'v*' | python3 -I .github/scripts/baseline_tag.py "$(tr -d '[:space:]' < VERSION)"   # must print v1.7.0_gg8 (prints v1.7.0_gg7 before the merge-in)
```
### Compare proof
```bash
python3 -I .github/scripts/compare_confluent_archives.py <gg8-export>/build/confluent/clickhouse-kafka-connect-v1.7.0_gg8.zip \
  <tip-export>/build/confluent/clickhouse-kafka-connect-v1.7.0_gg9.zip .planning/scripts/confluent-archive-allowlist-v1.7.0_gg9.txt   # exit 0, RESULT: PASS
```
### Read-backs after the publish (orchestrator, GET only)
```bash
gh api repos/ne1r0n/clickhouse-kafka-connect/releases --jq '.[] | {id, tag_name, author: .author.login, draft, assets: [.assets[]|{name,size,uploader: .uploader.login}]}'
gh api repos/ne1r0n/clickhouse-kafka-connect/git/ref/tags/v1.7.0_gg9
gh api --allow-escape-sequences repos/ne1r0n/clickhouse-kafka-connect/actions/jobs/<job id>/logs | sed 's/\x1b\[[0-9;]*m//g' | grep -E 'Baseline|Archive compare'
```
### FORK-DELTA numbers, measured once on the release tip
```bash
git diff --shortstat v1.7.0 HEAD -- src build.gradle.kts gradle .github      # 366 / 48361 / 1288 at research time
git diff --shortstat v1.7.0 HEAD -- src/main                                 # 44 / 3656 / 349 at research time
git diff --shortstat v1.7.0_gg8 HEAD -- src build.gradle.kts gradle .github  # 6 / 384 / 34
python3 -I /tmp/gsd51r/recount.py v1.7.0_gg8 HEAD                            # identical 29, import_only 14, modified 20, new 10, differ 44 at HEAD
```
(The recount script is a scratch file written under `/tmp/gsd51r/`; Plan 1 should create its own committed copy under the phase directory rather than depend on `/tmp`.)

## State of the Art

| Old | Current | Impact |
|-----|---------|--------|
| gg8: pre-tag was a retag to the previous published tip because the branch's own commit was wrong | gg9: `pre-v1.7.0_gg9` is the published tip `3f09b98d` directly | no retag question, no "also tag" wording problem |
| gg8: ROADMAP's "left count 0" before merge was wrong (1 expected) | gg9 ROADMAP says left count 0 *after* the merge-in; before it reads `1	53` | check wording in plans: read "left 1 and the one commit is `3f09b98d`" before, "0" after |
| gg8 allow-list: 17 rows (six `src/main` files plus identity) | gg9 projected 7 rows (three files plus identity) | new file, not a copy |
| gg8: `integrationTest` skipped by the user's answer; two equal suites | gg9: `integrationTest` required (or failures attributed); one suite | plan 3 adds a 30 to 40 minute step |
| gg8: scratch branches deleted (RLS-06) | gone from origin | no U6 |
| gg8: operator note with a rehearsed rollback block | none (user's decision) | smaller rehearsal; FORK-DELTA/CHANGELOG carry the consequence |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The allow-list will have 7 exact rows and totals `changed 7 same 7508` (nothing was built this session) | 4.4 | Plan 3 measures; any other count is a finding. Low |
| A2 | The orchestrator, not the user, runs the origin writes on the user's direct word per step (gg8 practice, E-21 q1) | 5 | The handoff files are the wrong shape; ask at the bundle |
| A3 | The default OpenJ9 17 test JVM can run `integrationTest` (gg7's first attempt failed in 16 s with a class-version-65 error; gg8 and Phase 50 ran `test` and `testUnit` fine on it) | 4.3 | An immediate failure; escape `-PjavaVersion=21`, recorded as a user-judgement item. Medium |
| A4 | The whole `integrationTest` task is about 30 to 40 minutes locally and yields 55 tests with one skip (Phase 31 E-18, gg7 E-22; nothing was run this session) | 4.3 | Longer wall time; a different count is a finding to attribute |
| A5 | `pre-v1.7.0_gg9` is created as a local lightweight tag on `3f09b98d` by the executor or orchestrator and pushed only on the user's word (CONTEXT locks the name, not the creation step) | Loud item 4 | The user wants the tag annotated or created at push time; ask at the bundle |
| A6 | The publication timeline fits one UTC day, so the DATE commit and the merge share a date | 2 | A midnight crossing triggers C-7 and a new `X0` |
| A7 | Keeping the optional scratch dry run (U2) is wanted although REL-03 names only the merge-in, the push and green CI | 5 | Without it the first compare on a runner is the publish run |
| A8 | `ClickHouseCloudTest` skips without cloud properties, as AGENTS.md says (not verified in code or by a run) | 4.3 | One more skip than expected, or a failure |
| A9 | The tail gate also passes on the final tip after the bump commit (the merge-in alone passed on the dangling probe, `anchor_commits=338 ... result=PASS`, measured) | Loud item 3, Tail-gate probe result | A count mismatch on the `VERSION` row; the script names the commit |

## Open Questions

1. **Keep U2 (the optional release dry run)?** Known: gg8's cost 2.5 minutes and proved the compare chain on a runner; REL-03 does not name it. Recommendation: yes; ask at the bundle as its own word G3b.
2. **Review end state.** Known: gg8 stopped at round 5 with the last two fixes unreviewed by the user's choice, which is why REV-01 exists. Recommendation: run until a round finds nothing; ask the user after round 3 as the gate requires; do not let an executor apply a fix that needs `src/test/build/.github` (gap closure to Phase 50).
3. **Where do the gate totals go in FORK-DELTA?** Known: the "Measured on the release tip before the release gates" sentence exists (gg8: 2325, 2928, 218). Recommendation: update that one sentence to the Phase 51 measurements (testUnit, suite, skips, anchors rows, plus `integrationTest` outcome in words only if it was run on this tip), and add the gg9 table rows, commands and paragraph; keep the gg8 rows.
4. **Rollback rehearsal form (no note).** Recommendation: the three-command rehearsal in Section 5 on `D` and on `M'`; record it as evidence, not as published text.
5. **CHANGELOG release-identity bullet and the dated heading.** Recommendation: add one "release identity" bullet (read from the code: JMX `version=` and the client name read `v1.7.0_gg9`) only if the planner wants gg6/gg7/gg8 parity; set the date in the DATE commit before U1, not before the freeze.
6. **`integrationTest` JVM.** Recommendation: default toolchain first; fall back to `-PjavaVersion=21` on the immediate class-version failure and put the choice to the user at the bundle (gg7 bundle did).
7. **One or two `test` suites.** ROADMAP criterion 4 says one; gg8 had two equal. Recommendation: one, offer a second at the bundle at the cost of about 3.5 minutes.
8. **Tail-gate probe on the dangling merge: done, PASS (see "Tail-gate probe result").** Command run: `PRE_TAG=pre-v1.7.0_gg8 UPSTREAM_REF=83808df9a0993cf49b2ceaa4633c782e550c0180 CONFLICTED_PATHS_FILE=.planning/scripts/conflicted-paths-v1.7.0-tail-3.txt bash .planning/scripts/verify-merge-invariants.sh 12e2cf17cca9f5b17917dd9aceaa38b44f3f8b10 df2f3da22d42834cfb846e6131c59e86fd49f143`, log `/tmp/gsd51r/tail-probe.log` (scratch; do not depend on it). Result: `result=PASS`, exit 0. No open question remains about the merge-in and the tail gate; the open point is only to re-run it on the final SHA.

## Tail-gate probe result

Measured (finished 2026-11-07T20:32:14Z; started 20:10:49Z, so about 21.5 minutes with nothing else running and swap near 96 %): `tail-probe.log` reads

```text
invariants: provenance_paths=11 anchor_commits=338 anchor_rows=225 marker_commits=356 anchor_exempt=0 result=PASS
tg_exit=0
```

So the tail gate in the Phase 48 to 50 form (`PRE_TAG=pre-v1.7.0_gg8`) passes over the range `12e2cf17..df2f3da2`, which includes the new tree-neutral merge of `origin/custom_build` and every Phase 50 commit, with `anchor_rows=225`. The real gate on the frozen tip must be run again on its explicit SHA (the probe commit is dangling and the bump and Phase 51 commits are not in it); budget about 20 to 25 minutes for it, longer than gg8's 15 minutes because the range grew by about 50 commits. Assumption A9 is therefore a measured pass for the merge-in, not for the bump commit (the bump moves the `VERSION` row in the same commit, which the gate checks).

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| Docker via colima profile `vz` | `test`, `integrationTest` | yes, running | client 29.8.2, server 27.4.0, `colima list`: `vz` Running 8 CPU 16GiB | `colima start -p vz` (never bare `colima start`) |
| ClickHouse `latest` image | `test`, `integrationTest` | yes, local | `sha256:739e099abd1157390960a59e4532d21781d8fde57e6e4151cb920ea02c30b1ce`, created 2026-10-26T00:06:54Z; same digest on Docker Hub now | none; do not `docker pull` |
| JDK 17 toolchain / JDK 21 | build, suites | Semeru 17.0.9 (three entries) and OpenJDK 21.0.12.1 | `-PjavaVersion=21` property exists (`build.gradle.kts:235`) | `-PjavaVersion=21` |
| Gradle wrapper | archive builds, `clean generateVersionFile`, suites | yes (not run this session) | wrapper in tree (Gradle 9.8.2 at gg8) | none |
| python3 | scripts | yes | 3.14.8 | none |
| `gh` authenticated | read-only GETs, job logs, dispatches on the user's word | yes (`ne1r0n`) | n/a | unauthenticated `curl` |
| git | merges, worktrees, `--attr-source` | yes | 2.50.1 | none |
| Network (github.com, api.github.com, Docker Hub) | reads | yes | n/a | none |
| Host memory | JVM stability | swap about 96 % used (`31407.56M` of `32768.00M`) | n/a | `./gradlew --stop`, `-PjavaVersion=21` |
| Disk | archive exports, build dirs | 301 GiB free on `/` | n/a | none |

**Missing dependencies with no fallback:** none. Origin, GitHub Actions and the user's approvals are inputs, not tools.

## Validation Architecture

Skipped: `workflow.nyquist_validation` is `false` in `.planning/config.json` [VERIFIED: config read this session, `'nyquist_validation': False`]. The gate commands, expected totals and the three live checks are in Section 4; the per-requirement checks are: REL-01 `VERSION`, anchors row, generated constant, heading date; REV-01 `51-review-check.py rounds/agents/disposition`; REL-02 `51-evidence-check.py junit/skips/failed` and the #870 case count; REL-03 the recheck block, the freeze checks and the `gh api .../actions/runs?head_sha=` read.

## Security Domain

`workflow.security_enforcement` is `true`, `security_asvs_level` 1, `security_block_on` `high` [VERIFIED: config read this session].

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication, V3 Session | no | none in scope |
| V4 Access Control | yes (process) | only the user's direct word authorises an origin write; executors refuse relayed approvals; the release job's token has `contents: write` on that job only [VERIFIED: release.yaml header, workflow-level `permissions: contents: read`, job-level `contents: write` and `actions: read`] |
| V5 Input Validation | yes | the compare script escapes archive entry names before logging; the allow-list loader refuses catch-all and leading-wildcard rows; `dry_run` is a typed boolean input |
| V6 Cryptography | no new use | archive digests are SHA-256, read from the run or `gh api`, never hand-computed |
| V10/V14 Supply chain and configuration | yes | no package added; actions pinned to full SHAs with version comments (`WorkflowActionPinGuardUnitTest`); `.github`, `gradle`, `build.gradle.kts` unchanged since gg8 |

### Known Threat Patterns
| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| Accidental push of the wrong ref or SHA | Tampering | the plan's push commands are exact refspecs with a pre-check list per step (`${X0}:refs/heads/sync/v1.7.0`, `${M}:refs/heads/custom_build`); one word authorises one step; no `--tags`, `--all`, `--mirror` |
| Force push or history rewrite of `custom_build` | Tampering | never `--force`; `M'` is a descendant of `3f09b98d` (the push reads "fast-forward" as in gg8 E-26); a rebase of anything pushed is forbidden by criterion 1 |
| Accidental publish or wrong ref for `release.yaml` | Tampering | run-name must read `(publish)` only for `custom_build`; dry-run-from-any-other-ref rule; tag-absent gate; tests gate; separate handoff per step |
| Unreviewed release documents (CHANGELOG and FORK-DELTA claims stronger than their pins) | Repudiation / Information disclosure | orchestrator-spawned fresh reviewer, attested by agent ids; rounds until zero; the gg8 round-5 fixes are on the reading list; dispositions recorded |
| Stale CI evidence (a green run for a different SHA, or a `tests.yaml` run cancelled by a tag push) | Tampering | `gh api .../actions/runs?head_sha=<SHA>` shows exactly one `tests.yaml` run, success, still one after 120 s; tag pushed after the branch run; the release workflow's own tests gate reads the run for `GITHUB_SHA` |
| Stale local evidence (gates run on a tree that differs from the pushed one) | Tampering | the freeze checks (same-as-gated outside `.planning` and `CHANGELOG.md`, scripts same, CHANGELOG numstat `1 1`) before U1, `M'` and U3; `clean generateVersionFile` before the live gates |
| Hosts, connector or deployment names, secrets in published docs and `.planning` | Information disclosure | `51-hygiene-check.py` (default and `--strict`) over every file added or modified since `3f09b98d`; angle-bracket values only; `gh` tokens never written |
| Publishing the local `.planning` tail | Information disclosure | the bundle prints the live unpublished-commit count (53 today, more after this phase) and says that deleting a branch does not unpublish; hygiene scan precedes U1 |
| Rollback advice that damages state | Tampering | no gg9 rollback commands are published; CHANGELOG and FORK-DELTA state only the `_version` consequence; reviewer confirms no document tells anyone to empty a table |

## Sources

### Primary (HIGH confidence, opened or run this session)
- `.planning/phases/51-review-release-publication/51-CONTEXT.md`; `roadmap.get-phase 51` section; `.planning/REQUIREMENTS.md` (REV-01, REL-01, REL-02, REL-03, lines 29-35); `.planning/STATE.md` (lines 385-465: Blockers/Concerns, `[Publish]`, `[Upstream]`, `[Repo]`, Operator Next Steps); `.planning/ROADMAP.md` (User-Owned Gates, lines 255-267); `.planning/config.json`
- Phase 50: `50-VERIFICATION.md`, `50-REVIEW.md` (header), `50-REVIEW-DISPOSITION.md`, `50-COMMAND-EVIDENCE.md` (E-01, E-09, E-10)
- gg8 precedent: `.planning/milestones/v1.7.0_gg8-phases/49-release-publication/49-RESEARCH.md` (all), `49-ORCHESTRATOR-RUNBOOK.md`, `49-USER-DISPATCH-1-SCRATCH-DRYRUN.md`, `49-COMMAND-EVIDENCE.md` (E-01, E-02, E-08 to E-11, E-20 to E-30), `49-REVIEW.md` (WR-20, WR-21 and the mandated confirmations), `49-rehearse.sh` (header)
- Code and documents: `.github/workflows/release.yaml` (lines 1-140), `tests.yaml` (lines 1-60), `.github/scripts/bump_version.py`, `baseline_tag.py` (by execution), `.planning/scripts/verify-merge-invariants.sh` (lines 1-90), `confluent-archive-allowlist-v1.7.0_gg8.txt`, `fork-anchors.txt` (VERSION row and the Phase 50 additions), `build.gradle.kts` (lines 10-30, 165-246, 385-400), `CHANGELOG.md` (lines 1-42), `docs/FORK-DELTA.md` (lines 5, 75, 145, 150-215, 315-329), `docs/ROLLOUT-v1.7.0_gg8.md` (Rollback and D3), `.gitattributes`, `DebeziumRecordConvertor.java` (`extractMySqlBinlogVersion`), `DebeziumRecordConvertorTest.java` (display names), the Phase 50 gate JUnit XML (`build/test-results/test/TEST-...DebeziumRecordConvertorTest.xml`)
- Memory notes listed under Project Constraints
- Commands run (read-only unless stated): `git fetch origin`, `git rev-parse/rev-list/merge-base/merge-tree --write-tree/commit-tree (dangling)/diff/log/show/tag/ls-remote/worktree list/status`, `gh api` GETs (open PRs, releases, runs for `3f09b98d`, branches, `branches/custom_build` protected flag, upstream pulls, commits, issues), `gh auth status`, `curl` GETs (upstream PRs 870, 861, 855, 854, 788, issue 870, Docker Hub `latest` tag), `docker image inspect`, `docker version`, `colima list/status -p vz`, `sysctl vm.swapusage`, `bump_version.py gg` on scratch copies, `baseline_tag.py` on tag lists, two `python3 -I` scripts under `/tmp/gsd51r/` (src/main recount; JUnit XML pin count), a background run of `verify-merge-invariants.sh` on the dangling probe commit

### Secondary and tertiary
- None. No web documentation was needed; nothing depends on a library API.

## Metadata

**Confidence breakdown:**
- Repository, origin, upstream and workflow facts: HIGH (read or measured this session)
- Allow-list projection (7 rows): MEDIUM (derived; no archive was built, by instruction)
- FORK-DELTA numbers: HIGH for the shortstat and recount figures (measured), to be re-measured at the release tip
- `integrationTest` mechanics: MEDIUM (read from the build file and two earlier measurements; not run, and the default-JVM question is open)
- Publication sequence: HIGH for the local and workflow facts (workflows unchanged since the gg8 run that succeeded); MEDIUM for the runner half of gg9 (the baseline `v1.7.0_gg8` worktree build has not yet run on a runner)
- Pitfalls: HIGH, each from a measured state or a recorded incident

## Upstream state (task item 5), measured 2026-11-07

| Item | Reading |
|------|---------|
| upstream `main` | `83808df9a0993cf49b2ceaa4633c782e550c0180` (`Merge pull request #857 ...`, 2026-11-03T19:30:20Z), unchanged since the gg8 research |
| tags past `v1.7.0` | none: `git ls-remote --tags --refs upstream 'v*'` ends `v1.7.0` -> `379b8d018c090ba5279c2a9f86dbfe4934a19329` |
| upstream PRs | #861 open `b62e0ae4`, #855 open `ddabf28b`, #854 open `69d1efc5`, #788 closed (not merged), all unchanged; one new open PR, #868 `06a0fa08` "Note that the connector works with Cloud and self-hosted" (docs) |
| upstream issue #870 | **open**, title "debeziumCDCEnabled: MySQL _version is not monotonic, so updates and deletes are dropped after a binlog rotation or an initial snapshot", `updated_at` 2026-11-06T18:11:20Z, 0 comments, not a pull request; a search of upstream PRs for "870" returned nothing |
| Own fix upstream? | No: no merged or open upstream PR references #870 (GitHub search over PRs empty; `main` unchanged since the tail the fork absorbed). So `DebeziumRecordConvertor.extractVersion` will not conflict at the next sync **today**; recheck at the pre-push recheck block and at the next sync |

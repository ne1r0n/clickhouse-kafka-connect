---
phase: 49-release-publication
verified: 2026-11-06T21:00:00Z
status: passed
score: 8/8 must-haves verified
covered_files:
  - ".planning/phases/49-release-publication/49-01-PLAN.md"
  - ".planning/phases/49-release-publication/49-01-SUMMARY.md"
  - ".planning/phases/49-release-publication/49-02-PLAN.md"
  - ".planning/phases/49-release-publication/49-02-SUMMARY.md"
  - ".planning/phases/49-release-publication/49-03-PLAN.md"
  - ".planning/phases/49-release-publication/49-03-SUMMARY.md"
  - ".planning/phases/49-release-publication/49-04-PLAN.md"
  - ".planning/phases/49-release-publication/49-04-SUMMARY.md"
  - ".planning/phases/49-release-publication/49-05-PLAN.md"
  - ".planning/phases/49-release-publication/49-05-SUMMARY.md"
  - ".planning/scripts/confluent-archive-allowlist-v1.7.0_gg8.txt"
  - ".planning/scripts/fork-anchors.txt"
  - "CHANGELOG.md"
  - "VERSION"
  - "docs/FORK-DELTA.md"
  - "docs/ROLLOUT-v1.7.0_gg8.md"
covered_digest: "v4:sha256:6ac1bb4532f7be1940f350e96596e18887e39412d2982bf37f14027218e1deb1"
behavior_unverified: 0
overrides_applied: 0
---

# Phase 49: Release & Publication Verification Report

**Phase Goal:** `v1.7.0_gg8` is published on `custom_build`, with an independently reviewed rollout note, a passing gg8 allow-list compare on the final tree, two green suites, one green `tests.yaml` run on the published SHA before the publish run creates the tag, and the two client-0.11.0 scratch branches gone from `origin`. Every origin write happens only on the user's direct word.
**Verified:** 2026-11-06
**Status:** passed
**Re-verification:** No, initial verification
**Method:** read-only git and GitHub (`git ls-remote`, `git show`, `git diff`, `gh api` GET). No push, dispatch, delete or comment. The two full suites and `testUnit` were not re-run by the verifier; they are verified from the recorded evidence plus the independent GitHub CI record on the published SHA (see the notes).

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | SC1 (RLS-01): `VERSION` reads `v1.7.0_gg8` via `bump_version.py`, the anchors row moves with it, CHANGELOG has the `1.7.0_gg8` section, FORK-DELTA is final | VERIFIED | `git show 3f09b98d:VERSION` is `v1.7.0_gg8`. The only commit touching `VERSION` and `fork-anchors.txt` since `a968e486` is `b6666fe7`, which changes both files by 1/1 lines; the diff is `VERSION v1.7.0_gg7 -> v1.7.0_gg8`, one row (BLD-07). The `.github/scripts/bump_version.py` script exists, and E-02 records its run, the generated constant `ARTIFACT_VERSION = "v1.7.0_gg8"` after `clean`, and 52 passing `BumpVersionScriptUnitTest` cases. `python3 -I 49-evidence-check.py anchors ... --rows 218` on HEAD reads `rows=218 bad=0`. The published CHANGELOG starts `# 1.7.0_gg8, 2026-11-06`; its lines 112 to end are byte-identical to `v1.7.0_gg7`'s whole CHANGELOG (`cmp` equal against `9483476:CHANGELOG.md`). The gg8 section names #640, #838, both clients' timeout limits, the `stop()` fix, the unbounded redelivery and retry-budget decision, and `ESCAPED_NEWLINE`. The FORK-DELTA raw numbers re-measured by me match (`v1.7.0..v1.7.0_gg8`: 364 files +47983 -1260 wide, 43 files +3578 -333 `src/main`). |
| 2 | SC2 (RLS-02): the gg8 allow-list holds exact rows generated last, and the compare reads 0 unallowed 0 stale | VERIFIED | `git show 3f09b98d:.planning/scripts/confluent-archive-allowlist-v1.7.0_gg8.txt` has exactly 17 data rows, all exact paths; the only `*` in the file is in a comment, so there is no wildcard row. The 17 are six changed `src/main` classes plus their inner classes, `Version`, `SinkTaskStatistics` and `META-INF/MANIFEST.MF`. The six changed `src/main` files agree with `git diff --name-only v1.7.0_gg7 v1.7.0_gg8 -- src/main`. The CI annotation on publish job 128120004750 reads `exit 0, 0 unallowed, 0 stale rows, baseline v1.7.0_gg7, allow-list .planning/scripts/confluent-archive-allowlist-v1.7.0_gg8.txt`. The runner compare ran on the published SHA, so this is independent of the local E-11 run. |
| 3 | SC3 (RLS-03): the rollout note labels every effect, and fresh `gsd-code-reviewer` rounds reviewed it with the CHANGELOG, FORK-DELTA and the Phase 48 notes, every finding dispositioned | VERIFIED (accepted deviation, see below) | `docs/ROLLOUT-v1.7.0_gg8.md` is in the published tree (188 lines). `49-note-check.py rows` reads `rows=22 measured=15 code=18 derived=3`, `labels` reads `3 of 3 defined`, and `forbidden` reads `0 lines` (no planning identifier in the note). `49-review-check.py rounds` reads `[(1,15),(2,6),(3,5),(4,4),(5,2)] decision=True` and `agents` reads `rounds=5 distinct=5` with five different agent ids. `49-REVIEW.md` has 32 finding headings. `49-REVIEW-DISPOSITION.md` has 32 `fixed` dispositions, 0 rejected, 0 open. The user authorised rounds 4 and 5, which ROADMAP allows ("at most three unless the user authorises more"), and answered "Accept as recorded" after round 5 (E-09). The literal "until one finds nothing" was not met: round 5 found two, and the two fixes (WR-20, WR-21, `315f5de1`) have no fresh reviewer. That ending is the user's recorded decision, listed as accepted in the brief, so it is not a gap. |
| 4 | SC4 (RLS-04): two equal full suites on one pinned `latest` build with V2, `testUnit` green with Docker unreachable, anchors gate passes | VERIFIED (from recorded evidence, not re-run) | E-13 records two `--rerun` suites of 2928 tests, 0 failures, 0 errors, 18 skips (7 named plus 11 state-mismatch, 0 unexpected), equal per testcase (`removed=0 added=0`), one image digest `sha256:739e099a...` and `SELECT version()` = `26.10.3.7`, read before run 1, after run 1 and after run 2, with V2. E-12 records `testUnit` at 2325 tests, 0 failures, with `docker info` exit 1, the tail gate `anchor_rows=218 result=PASS` on the explicit SHA `d9b10b9b`, and the anchors mirror. The tree published equals the gated one: `git diff d9b10b9b 3d832375` outside `.planning` is the CHANGELOG line 1 date only, and the allow-list and scripts are identical to the gated head. The CI `tests.yaml` job `ClickHouse latest Client version V2 tests` on the published SHA is green (run 42281577182), so the V2 and `latest` build is independently confirmed by GitHub, though this is not the same pinned image. I have no independent recomputation of the 2928 and 2325 counts; the XML snapshots were under `/tmp/gsd49`. |
| 5 | SC5a (RLS-05): `custom_build` is a non-force `--no-ff` merge whose tree equals the rehearsed tip; exactly one `tests.yaml` run on the published SHA is green; the publish run created the tag and the release | VERIFIED | `git ls-remote origin` reads `refs/heads/custom_build` at `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e`. `git cat-file -p` shows parents `94834763...` and `3d832375...` in that order, and the tree `ee977daf` equals `3d832375`'s tree (X0). X0 differs from the gated and rehearsed head `d9b10b9b` only in CHANGELOG line 1 (`Unreleased` to `2026-11-06`, U-3), and the merge message contains the rollback and the shipped changes. `gh api actions/runs?head_sha=3f09b98d` returns total 2: `ClickHouse Kafka Connect Tests CI` (push, run 42281577182, success, job `ClickHouse latest Client version V2 tests` success) and `Release custom_build (publish)` (workflow_dispatch, run 42284002519, success). There is exactly one `tests.yaml` run, and it ran before the publish run (19:39 UTC, against 19:56 UTC). The publish run's steps `Check tests.yaml is green on this SHA`, `Check the release tag is absent` and `Publish release` are success, and the four dry-run steps are skipped. `gh api releases/tags/v1.7.0_gg8`: `draft=false`, `prerelease=false`, `target_commitish=3f09b98d`, author `github-actions[bot]`, exactly one asset `clickhouse-kafka-connect-v1.7.0_gg8.zip` (13572306 bytes) uploaded by `github-actions[bot]`. The tag ref `v1.7.0_gg8` -> `3f09b98d` (lightweight) is on origin, and no draft release remains. `refs/tags/pre-v1.7.0_gg8` is on origin at `9483476322e0d331e81c5b92ac266a18f0f01450`, the gg7 release merge. |
| 6 | SC5b (RLS-06): `scratch/clt-07-client-0.11.0` and `scratch/clt-07-prebump-0.9.6` are gone from `origin` (and the throwaway `sync/v1.7.0` too) | VERIFIED | `git ls-remote origin` (non-PR refs) lists only `custom_build` and `main` as heads. No `sync/*` and no `scratch/*` branch exists. `gh api repos/.../branches` lists `custom_build` and `main` only. E-30 records the two tips as ancestors of `M'`, so nothing was lost. |
| 7 | Scope: this phase edited no `src/`, test, `build.gradle.kts`, `gradle/` or `.github/` file | VERIFIED | `git diff --name-only a968e486 HEAD -- . ':!.planning'` lists exactly `CHANGELOG.md`, `VERSION`, `docs/FORK-DELTA.md`, `docs/ROLLOUT-v1.7.0_gg8.md`. The same list holds for `a968e486..3f09b98d`. `git diff --name-only 3d832375 HEAD -- . ':!.planning'` is empty, so nothing outside `.planning` changed after X0. Inside `.planning`, only `confluent-archive-allowlist-v1.7.0_gg8.txt` (new, 27 lines) and `fork-anchors.txt` (1 row) changed under `scripts/`. The worktree has only the two uncommitted `.planning/config.json` and `state.json` modifications, which are outside the phase's release content. |
| 8 | Every origin write was made on the user's direct word and by the orchestrator, never an executor | VERIFIED (by record; not provable from git) | E-21 records the user's answers to the bundle (`Go for U1 only`, one step per word). E-23 records U1 under `Go for U1 only (Recommended)`, E-24 `go for U2, dispatch the dry run`, E-25 the user's own message `publish`, E-26 reuses that word for the push of `M'`, E-27 `go for U4, dispatch the publish run`, E-28 `go for G6a, push the pre-v1.7.0_gg8 tag`, E-29 `Delete sync/v1.7.0 (Recommended)`, and E-30 `Delete both scratch branches` as a separate question after the publication was read back. Each entry is marked `orchestrator-run`. The five executor SUMMARYs (49-01 to 49-05) each state that nothing was pushed, and `49-05-SUMMARY.md` records E-15 to E-19 as pending handoffs. Every sequence of origin state I read independently (the tag created by the bot, the release author, the SHAs, the order of the two runs) matches the recorded order. A transcript of the user's words is not available to the verifier, so the "direct words" claim rests on the orchestrator's evidence entries. |

**Score:** 8/8 truths verified (0 present, behavior-unverified)

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `VERSION` | `v1.7.0_gg8` | VERIFIED | Published tree and HEAD both read `v1.7.0_gg8` |
| `.planning/scripts/fork-anchors.txt` | `VERSION` row moved with the bump, 218 rows | VERIFIED | One-line diff in `b6666fe7`, mirror `rows=218 bad=0` |
| `CHANGELOG.md` | gg8 section with the UTC merge date; released sections unchanged | VERIFIED | Heading `# 1.7.0_gg8, 2026-11-06`; lines 112 to end byte-equal to the gg7 CHANGELOG |
| `docs/FORK-DELTA.md` | final, raw numbers refreshed once | VERIFIED | Numbers recomputed from git and equal; one stale phrase noted under Anti-Patterns |
| `.planning/scripts/confluent-archive-allowlist-v1.7.0_gg8.txt` | 17 exact rows, no wildcard | VERIFIED | 17 data rows, no wildcard; CI compare 0 unallowed 0 stale |
| `docs/ROLLOUT-v1.7.0_gg8.md` | every row labelled, independently reviewed | VERIFIED | 22 rows, three label forms, 0 forbidden lines |
| `49-REVIEW.md`, `49-REVIEW-DISPOSITION.md` | 5 distinct agents, 32 findings fixed | VERIFIED | Checkers pass; 32 headings, 32 `fixed` |
| `49-COMMAND-EVIDENCE.md` E-01..E-30 | evidence for each gate | VERIFIED | E-12, E-13, E-21 to E-30 read and cross-checked to git and GitHub; E-15 to E-19 pending by design |
| `49-APPROVAL-BUNDLE.md`, `49-LOCAL-CLOSE-RECORD.md` | bundle and local close | EXISTS | Bundle valid; the close record is out of date (see Anti-Patterns) |

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|-----|--------|---------|
| `custom_build` `3f09b98d` | tests.yaml run 42281577182 | one push-event run on the SHA | WIRED | 1 run, success |
| tests.yaml run | publish run 42284002519 | the `Check tests.yaml is green on this SHA` gate | WIRED | Step success; notice says `successful tests.yaml runs ... : 1` |
| publish run | tag `v1.7.0_gg8` and the release | `Publish release` step (`gh release create`) | WIRED | Release author, asset uploader and tag created by `github-actions[bot]` at `3f09b98d` |
| allow-list file | runner compare | `confluent-archive-allowlist-<VERSION>.txt` picked by `VERSION` | WIRED | Annotation names the gg8 file; baseline `v1.7.0_gg7` selected |
| `pre-v1.7.0_gg8` | rollback in the note | tag at `94834763` (equals `v1.7.0_gg7`) | WIRED | On origin at `9483476322e0d331e81c5b92ac266a18f0f01450` |
| rollback block in the note | `49-rehearse.sh` | frozen script on `M'` | WIRED (record) | E-25 `rehearsal: PASS`, block hash `2f30bd7d...` unchanged since E-05 |

### Data-Flow Trace (Level 4)

Not applicable: the phase edited no runtime code (only documents, `VERSION`, the allow-list and anchors rows).

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| anchors mirror at HEAD | `python3 -I 49-evidence-check.py anchors .planning/scripts/fork-anchors.txt --rows 218` | `rows=218 bad=0` | PASS |
| rollout note rows and labels | `49-note-check.py rows`, `labels`, `forbidden` on the published note | `rows=22`, `3 of 3 defined`, `0 lines` | PASS |
| review rounds and agents | `49-review-check.py rounds`, `agents` | 5 rounds, 5 distinct ids, decision recorded | PASS |
| FORK-DELTA raw numbers | `git diff --shortstat v1.7.0 v1.7.0_gg8 -- src build.gradle.kts gradle .github` and `-- src/main` | 364 / 47983 / 1260 and 43 / 3578 / 333, equal to the table | PASS |
| `testUnit`, full suites | not run by the verifier (heavy, Docker) | verified from E-12 and E-13 | SKIP, evidence only |

### Probe Execution

The phase's own `49-rehearse.sh` and checker scripts were not run as probes (the rehearsal needs a worktree and a merge); the rehearsal result is E-14 and E-25, and the published outcome is checked directly above. Not a gap.

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|-------------|-------------|-------------|--------|----------|
| RLS-01 | 49-01 | `VERSION` through `bump_version.py`; CHANGELOG, FORK-DELTA and anchors updated with their counts | SATISFIED | Truth 1: `b6666fe7` (VERSION and anchors row together), CHANGELOG gg8 section, FORK-DELTA numbers equal git |
| RLS-02 | 49-04 | gg8 allow-list generated from the final tree; dry run reads 0 unallowed 0 stale | SATISFIED | Truth 2: 17 exact rows; runner compare `0 unallowed, 0 stale rows` on the published SHA |
| RLS-03 | 49-02, 49-03 | rollout note labelled and through fresh-context review rounds | SATISFIED | Truth 3: 22 labelled rows, 5 distinct fresh reviewers, 32 findings fixed; round 5's two fixes unreviewed by the user's decision |
| RLS-04 | 49-01, 49-04, 49-05 | two equal full suites on `latest` x V2, `testUnit` green with Docker unreachable | SATISFIED | Truth 4: E-12, E-13 recorded, published tree equals the gated one; CI green on V2/`latest` for the published SHA |
| RLS-05 | 49-05 and the orchestrator tail | user-approved `--no-ff` merge, one green `tests.yaml`, tag and release by the publish run | SATISFIED | Truth 5 and 8: read back from git and GitHub |
| RLS-06 | the orchestrator tail | the two scratch branches deleted after a separate confirmation | SATISFIED | Truth 6 and E-30: neither branch on origin; confirmation recorded as a separate question |

No orphaned requirement: REQUIREMENTS.md maps RLS-01 to RLS-06 to Phase 49 and all six are claimed by the plans or the tail.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| `docs/FORK-DELTA.md` | 5 | The intro still says gg8 is "not yet published when this was written: the heading of the `1.7.0_gg8` section of `CHANGELOG.md` reads `Unreleased` until then". The published heading now reads `2026-11-06`. | Info | A stale sentence in a published, frozen document. It cannot be edited now without a new commit; the U-3 date commit was designed as a one-line CHANGELOG change only. Candidate for the next FORK-DELTA edit. |
| `.planning/phases/49-release-publication/49-LOCAL-CLOSE-RECORD.md` | 3 | It states "Local-complete ... Nothing was pushed ... origin `custom_build` reads `9483476...`, no `v1.7.0_gg8` tag exists", and RLS-05 and RLS-06 "pending". True when written, wrong now. | Info | Local-only planning record, superseded by E-21 to E-30. Close the record at the milestone close so no reader takes it for the final state. |
| `.planning/REQUIREMENTS.md`, `.planning/ROADMAP.md` | 54-59, 100-105, 169 | RLS-01 to RLS-06 are `[ ]` and `Pending`, Phase 49 unchecked | Info | Bookkeeping the orchestrator applies after this verification; not a code or release defect. The close record also asks for the RLS-06 wording change ("after the publish run"). |
| `.planning/` | n/a | Evidence commits after X0 (`3d832375`) are local only and not in the published merge | Info | Known and accepted; the published `M'` carries the `.planning` history up to X0. |
| `docs/` (round 5) | n/a | WR-20 and WR-21 (`315f5de1`) were not reviewed by a fresh reviewer | Info | Known and accepted by the user (E-09, bundle question 6); trigger recorded in the close record. |
| `integrationTest` | n/a | Not re-run in this phase (PL-11) | Info | Known and accepted by the user (bundle question 7, answer "Do not re-run"); the release changes no test or integration code path beyond Phases 45 to 48. |

No `TBD`, `FIXME` or `XXX` marker was added to a non-`.planning` file by this phase: only four documents changed outside `.planning`, and the id scan and hygiene checks (E-09, E-12) read clean.

### Human Verification Required

None open. The three human-judgment items of the close record (round-5 fixes unreviewed, `integrationTest` not re-run, the date commit) were put to the user at the approval bundle and answered (E-21 q5 to q7, U-3 and E-22); they are carried as accepted, not pending.

### Gaps Summary

No gaps. Every ROADMAP success criterion and every requirement RLS-01 to RLS-06 is satisfied against the live state of git and GitHub: `custom_build` is a `--no-ff` merge `3f09b98d` of `94834763` and the rehearsed X0, with one green `tests.yaml` run before the publish run, which created the tag and a non-draft release with one asset, all by `github-actions[bot]`. The rollback tag is on origin at the gg7 merge, and `sync/v1.7.0` and both `scratch/clt-07-*` branches are gone. The phase touched no file outside the four release documents, `VERSION` and two `.planning/scripts` files. Two limits on this verdict: the suite counts (2928, 2325) and the user's direct words rest on the recorded evidence, not on an independent recomputation, and the information-level stale statements above should be tidied at the milestone close.

---

_Verified: 2026-11-06_
_Verifier: Claude (gsd-verifier)_

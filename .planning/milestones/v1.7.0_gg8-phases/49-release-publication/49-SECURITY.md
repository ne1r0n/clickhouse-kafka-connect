---
phase: "49"
slug: release-publication
status: verified
threats_open: 0
asvs_level: 1
created: "2026-11-06"
---

# Phase 49 — Security

> Threat register verified by gsd-security-auditor against HEAD `c2a875d8` (25 rows: T-49-01 to T-49-20 plus five per-plan T-49-SC rows; plans 49-01 to 49-05 each carried a `<threat_model>`). Implementation is `git diff a968e486 c2a875d8`: outside `.planning`, `VERSION`, `CHANGELOG.md`, `docs/FORK-DELTA.md` and `docs/ROLLOUT-v1.7.0_gg8.md` (4 files, +300/-17); under `.planning/scripts`, the new 17-row `confluent-archive-allowlist-v1.7.0_gg8.txt` and one `fork-anchors.txt` row; plus the seven origin writes run on the user's words (E-21, E-23 to E-30). HEAD moved to `a664656a` during the audit. That commit adds only `49-VERIFICATION.md` (local; strict hygiene and `secrets` clean).
>
> Live checks in this audit:
> - **Origin:** refs, releases, the asset, workflow runs and the runtime token permissions, read with `git ls-remote`, `gh api` GET and `gh run view --log`.
> - **GitHub activity log:** the repository's own record of pushes, force-pushes, branch creations and deletions.
> - **Orchestrator transcript (`3895d240`):** main-thread user messages, AskUserQuestion answers, and every Bash call that writes to origin, in the main thread and in all 136 subagent transcripts.
> - **Helpers:** the md5 of all nine helpers equals the evidence header, and `49-rehearse.sh` equals E-05 (`67f30f31...`); each was committed once. Anchors read `rows=218 bad=0`. `49-note-check.py all` passes (`rows=22`), and the rollback block hashes to `2f30bd7d...7991`. `49-review-check.py` passes `rounds --max-rounds 5`, `agents` (5 distinct ids) and `disposition` (32/32 against the 95 phase commits). `49-allowlist-check.py rows --expect 17` passes. `49-doc-check.py numbers` passes against a fresh shortstat. `49-path-check.py` reads `unresolved=0`. `49-id-scan.py` reads `hits=0` on the CHANGELOG (at M') and on the note. `49-evidence-check.py index 30` and `rows E-21..E-30` pass.
> - **Test snapshots re-read:** testUnit 2325/0/0/2 (107 files); suite 1 and suite 2 each 2928/0/0/18 (156 files, `named=7 state_mismatch_cases=11 unexpected=0`). The per-testcase delta between the two suites, recomputed here, reads `removed=0 added=0 match=yes`.
>
> Not re-run: the suites, the tail gate, `clean generateVersionFile` and the archive builds. The E-02, E-04 and E-11 to E-13 records stand for them, together with the green `tests.yaml` runs on `X0` (42274736331) and on M' (42281577182) and the runner's compare in the dry run and the publish run.

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| published gg7 history -> local branch | the U-2 merge must change no tree | commits, trees |
| version files -> generated constant and release identity | `VERSION`, its anchors row and `Version.java` must agree | version string |
| measured numbers -> published documents | numbers must be measured, not retyped | counts, shortstats |
| evidence and documents -> repository text (hygiene) | no deployment, host, credential or planning identifier may leak into published text | text |
| rollback block in the note -> an operator's shell | the block must be the rehearsed one and must destroy no state | shell commands |
| downloaded asset and built archives -> scripts | untrusted data read by Python | zip files |
| reviewer output and fix text -> approval bundle and documents | reviews must be independent; fixes must be re-proven and stay in scope | findings, wording |
| the user's words -> a fourth review round, and every origin write | the only authority; a relayed approval is refused | approvals |
| built archives -> allow-list | the list must describe exactly the archive that release.yaml builds | archive entries |
| test results -> go decision | a crash or a drifted image must not read as green | JUnit XML |
| handoff documents -> a shell | a wrong command becomes a wrong origin write | refspecs, gh verbs |
| local `.planning` tail -> public origin | U1 and U3 publish the planning history | `.planning` files |
| release workflow token -> repository | the token must carry only what publishing needs | `GITHUB_TOKEN` scopes |
| close record -> milestone close | a pending step must not read as done | requirement status |
| local repository -> origin and GitHub | crossed only by the orchestrator on the user's direct word, one step per word | refs, releases |

## Threat Register

| Threat ID | Category | Component | Severity | Disposition | Mitigation | Status |
|-----------|----------|-----------|----------|-------------|------------|--------|
| T-49-01 | Tampering | U-2 merge and U-1 retag | high | mitigate | `77ea9c8c` has parents `816d3b55` and `94834763`, and its tree equals L0's (recomputed). `pre-v1.7.0_gg8` is a lightweight tag on `94834763`, locally (`cat-file -t` reads `commit`) and on origin (`matching-refs` object type `commit`). The tail gate read `result=PASS` on B1 (E-01) and on the gated head (E-12). The executor's retag was `git tag -f` locally, with no push in that command (transcript, 12:53:16Z). | closed |
| T-49-02 | Tampering | `VERSION`, anchors row, `Version.java` | high | mitigate | `b6666fe7` touches exactly `VERSION` and `fork-anchors.txt` (1/1 each; row `VERSION v1.7.0_gg7` becomes `v1.7.0_gg8`, `BLD-07`). It is the only first-parent commit touching either since `a968e486`. `build.gradle.kts:48` reads `VERSION`, and `:505-517` generates `ARTIFACT_VERSION = "${project.version}"` (E-02 read `v1.7.0_gg8`). Anchors read `rows=218 bad=0` live. M' has `VERSION` `v1.7.0_gg8`, and the runner built `clickhouse-kafka-connect-v1.7.0_gg8.zip` with `sink/Version.class` as an allowed difference. | closed |
| T-49-03 | Tampering | released CHANGELOG sections, Phase 47 bullets, FORK-DELTA numbers | high | mitigate | The `v1.7.0_gg7` CHANGELOG (71632 bytes) is a byte suffix of the tip's (81703). All 20 non-blank lines of the pre-existing `1.7.0_gg8` section occur in order in the completed section. `49-doc-check.py numbers` passes against a fresh `git diff --shortstat` (`364 47983 1260`, `43 3578 333`). The totals sentence (`FORK-DELTA.md:207`) holds 2325 and 2928, equal to E-04 and to the re-read snapshots. | closed |
| T-49-04 | Information disclosure | CHANGELOG, FORK-DELTA, evidence (hygiene scan) | medium | mitigate | Strict hygiene finds 0 hits on the added lines of all four documents and on 20 phase records and handoffs. `secrets` finds 0 on the evidence. `49-id-scan.py` reads `hits=0` on the CHANGELOG at M'. Values are in angle brackets; no host, DSN or credential appears. **Recorded deviation, not hidden:** E-04 recorded `added_lines_ids: none`, but five later 49-03 review fixes rewrote one-line FORK-DELTA paragraphs (`07a83cc7` line 48, `003eb385` :55, `63f6293e` :250, `ff52fe11` :252, `a5cb80cb` :258). Those lines carry planning identifiers and `.planning/phases/45..47` paths, and E-09's post-fix checks did not repeat that test. Compared token by token by the auditor, every identifier in those lines was already in the line it replaced: 0 new identifiers. They belong to the D-9 hand-off (the 12 evidence-path occurrences that move at the milestone close, close-record wording change 8). | closed |
| T-49-05 | Elevation of privilege | executor origin writes (plan 49-01) | high | mitigate | E-01 to E-04 read origin unchanged. The activity log shows no origin write between the gg7 publish and U1 (18:53:15Z). The 49-01 executor transcripts hold no push, dispatch or tag push, only the local U-1 retag. `pre-v1.7.0_gg8` was absent on origin until U5a. | closed |
| T-49-06 | Tampering | rollback block and rehearsal script | high | mitigate | `49-note-check.py rollback` passes on the four lines. The block's sha256 is `2f30bd7d...7991` live, equal to E-05, E-10, E-14 and E-25. `49-rehearse.sh` md5 `67f30f31...` equals E-05; it was committed once (`dc91ab0c`). The rehearsal on M' itself read `rehearsal: PASS` (E-25). | closed |
| T-49-07 | Repudiation | labels and scope stronger than the evidence | medium | mitigate | `49-note-check.py all` passes: `rows=22` (measured 15, code 18, derived 3), labels 3 of 3, closes 7 of 7, claims 0 outside the allowed set. E-06 traced the T-row durations to FORK-DELTA item 14 and the counts to the snapshots. Five independent rounds reviewed the rows (T-49-10). | closed |
| T-49-08 | Information disclosure | host, connector, identifier or `.planning` path in the note | medium | mitigate | `49-note-check.py forbidden` reads 0 lines. `49-id-scan.py` reads `hits=0` at `c2a875d8`. Strict hygiene is clean on the note and on `49-rehearse.sh`. `secrets` finds 0 on the note. The auditor's broad scan finds no credential, DSN, host or record value in the note. | closed |
| T-49-09 | Tampering | downloaded asset and built archives | low | mitigate | E-05 downloads the asset into `<new dir>/asset.zip` and checks `shasum -a 256` against the API digest (`gg7_asset_download_digest_equal: yes`) before running `python3 -I compare_confluent_archives.py ... <new dir>/asset.zip` with path arguments. The compare script is unchanged (`.github` has an empty diff since `94834763`). | closed |
| T-49-10 | Repudiation | review independence; a finding fixed without a commit | high | mitigate | Five distinct agent ids; `agents` passes and equals E-08 and E-09. The transcript shows five Agent-tool spawns by the main thread with `subagent_type: gsd-code-reviewer` (13:39, 14:00, 14:11, 16:01, 16:19Z); the meta of each file reads `gsd-code-reviewer`. `disposition` reads `findings=32 rows=32` against the phase commits; `open: 0`, `total: 32`. | closed |
| T-49-11 | Tampering | reviewer fix wrong or out of scope | high | mitigate | `src`, the build files, `gradle` and `.github` have an empty diff since `a968e486`. The only docs edits are FORK-DELTA and the gg8 note; the gg1, gg6 and gg7 notes are unchanged. E-09 records the fix re-proof (11 proposals corrected) and the owning checks after the last fix. The rollback block is unchanged, so no re-rehearsal was needed. | closed |
| T-49-12 | Elevation of privilege | review rounds 4 and 5 on a relayed approval | high | mitigate | The main-thread AskUserQuestion results read "Authorise round 4 (Recommended)" (16:00:45Z), "Authorise round 5 (Recommended)" (16:18:52Z) and "Accept as recorded (Recommended)" (16:35:49Z). Rounds 4 and 5 were spawned afterwards (16:01:46Z, 16:19:08Z). The disposition holds `round3_decision`, `round4_decision`, `round5_decision` and `authorised_rounds: 5`; `rounds --max-rounds 5` passes. | closed |
| T-49-13 | Tampering | allow-list hiding a difference | high | mitigate | 17 data rows, 0 glob characters (`*`, `?`, `[`): 16 exact connector-class paths plus `META-INF/MANIFEST.MF`. `rows --expect 17` passes. The rows equal the E-05 measured set (E-11 `projection_equal: yes`). Committed once (`dcf13360`), last among non-evidence commits; identical at M'. The publish run's compare logged `exit 0, 0 unallowed, 0 stale rows` and `RESULT: PASS` (19:58:25Z). E-11 mutations: a stale row exits 1, a deleted row exits 1, a leading wildcard exits 2. `AllowListWildcardRuleUnitTest` reads every list with the prefix (`:35`, `:84`, `:93`) and was green in E-12 (14/14). | closed |
| T-49-14 | Repudiation | crashed JVM, drifted image or changed test set read as green | high | mitigate | The snapshots, re-read with the helpers, equal E-04 and E-13. The two-suite per-testcase delta was recomputed by the auditor (`match=yes`). Digest `sha256:739e099a...` and `SELECT version()` `26.10.3.7` read the same before run 1, after run 1 and after run 2. `crash_files_left: none`. CI `tests.yaml` was green on `X0` and on M'. | closed |
| T-49-15 | Elevation of privilege | executor origin writes (plan 49-04) | high | mitigate | E-12 and E-13 read origin unchanged (`94834763`, no `sync/*`, no gg8 tag). The activity log shows no write in that window. The 49-04 subagent transcripts hold no push or dispatch. | closed |
| T-49-16 | Elevation of privilege | relayed approval; executor publication | high | mitigate | All seven origin writes ran from the main thread (`isSidechain=false`), each seconds after the user's own message or AskUserQuestion answer (table below). No subagent transcript holds a push, a `gh workflow run` or a release change. M' was built by the main thread at 19:39:04.966Z, 32 s after "publish" (commit time 19:39:05Z). Runbook `:3` (executor boundary) and `:5` (relayed approvals refused). E-20 recorded `keep_alive_ref_absent: yes` and `scratch_branches_present: yes` at the local close. | closed |
| T-49-17 | Tampering | handoff with a tag push, force, `--tags`/`--all`/`--mirror` or a mutating `gh` verb | high | mitigate | Every write-shaped line in the five handoffs, the runbook and the bundle uses an exact refspec. None has force, a `+` refspec, `--tags`, `--all` or `--mirror`, and none pushes `v1.7.0_gg8`. The only `gh` writes are the two intended `gh workflow run` dispatches. Publish handoff `:17` says "You do NOT push a tag named `v1.7.0_gg8`". The publish log reads "tag v1.7.0_gg8 is absent" at 19:58:27Z, and the release was published by `github-actions[bot]` at 19:58:30Z. | closed |
| T-49-18 | Repudiation | pending step counted as passed | high | mitigate | E-15 to E-19 are byte-identical to `f55f3933` with five `pending (user-gated)` verdicts. The close record is unchanged since `e16b90a1` and reads RLS-05 and RLS-06 as pending. The 49-05 SUMMARY's `requirements-completed` lists RLS-04 only. REQUIREMENTS still reads Pending for every RLS row. | closed |
| T-49-19 | Information disclosure | U1 and U3 publishing secrets or environment names | medium | mitigate | Reproduced by the auditor: default hygiene on the 23 files added since L0 finds 0 hits; strict hygiene finds 0 on 20 records and handoffs and on the added document lines; `secrets` finds 0 on the evidence. Over all 305 files added or modified since `94834763`: `secrets` finds 0 apart from 11 self-matches (byte-identical copies of the evidence helper, md5 `7123d354...`, matching its own regex text). Default hygiene finds 49 plain-word hits, all in older text (see Informational). A broad scan of the 63985 added lines finds no credential, token, PEM, JWT, DSN with credentials, cloud hostname, Debezium topic, connector config name or record value. Bundle question (3) states the live counts (292 commits, 42 files, 253 `.planning` files). | closed |
| T-49-20 | Tampering | scratch deletion losing work; date commit carrying more than the date | medium | mitigate | The activity log shows both deletions at 21:10:28Z from `de8c685b` and `939e8992` (the recorded tips). Both are ancestors of M' (recomputed). The separate confirmation, "Delete both scratch branches" (AskUserQuestion, 21:09:47Z), named both branches and the command. The date commit `ee04572b` has numstat `1 1 CHANGELOG.md`, changes `Unreleased` to `2026-11-06`, and leaves the rest of the file byte-identical; `ids: hits=0` at M'. | closed |
| T-49-SC (01) | Tampering | package installs | low | accept | AR-49-01. The nine helpers import only standard-library modules (checked with `sys.stdlib_module_names`; no network module). | closed (accepted) |
| T-49-SC (02) | Tampering | package installs | low | accept | AR-49-01. `49-rehearse.sh` calls no network tool and never pushes, fetches or tags (`:11`). | closed (accepted) |
| T-49-SC (03) | Tampering | package installs | low | accept | AR-49-01. Review-only plan; nothing installed. | closed (accepted) |
| T-49-SC (04) | Tampering | package installs | low | accept | AR-49-01. Build files have an empty diff since `a968e486`; no binary in the phase diff. | closed (accepted) |
| T-49-SC (05) | Tampering | package installs | low | accept | AR-49-01. Documents only; build files unchanged. | closed (accepted) |

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-49-01 | T-49-SC (01-05) | Nothing installed and no dependency change in this phase. `build.gradle.kts`, `settings.gradle.kts`, `gradle/`, `gradle.properties`, `gradlew` and `gradlew.bat` have an empty diff against `a968e486`; the phase diff holds no binary; the phase scripts use only the standard library. | plan disposition (49-01..49-05); auditor | 2026-11-06 |

## Checks Asked For Beyond The Register

- **No secrets, tokens, hostnames, connector names, DSNs or record data since `94834763`: closed.** Details under T-49-19. The only address hit outside versions and loopback is `192.168.64.4`, the local colima VM. It sits in an archived Phase 42 research file and was already in the gg7 tree in other files; this phase did not add it.
- **No dependency change in this phase: closed** under AR-49-01. The release does carry, against gg7, the test-scope `connect-json` entry in `build.gradle.kts` and `gradle/libs.versions.toml`, but that came with upstream's tail before `a968e486` and the archive's library table is unchanged (18 libraries, E-05).
- **Every origin write was a plain non-force push, a named deletion or an intended dispatch, on a user word recorded verbatim: closed.**

| Step | User's word (verbatim; main thread; UTC) | Write (main thread; UTC) | Independent read |
|------|-------------------------------------------|---------------------------|------------------|
| U1 | "Go for U1 only (Recommended)" (AskUserQuestion, 18:51:43) | `git push origin "${X0}:refs/heads/sync/v1.7.0"` (18:53:11) | activity `branch_creation` 18:53:15 to `3d832375`; tests.yaml 42274736331 success |
| U2 | "go for U2, dispatch the dry run" (19:30:18) | `gh workflow run release.yaml ... --ref sync/v1.7.0 -f dry_run=true` (19:30:23) | run 42280220884 success; no draft and no dry-run tag left |
| U3 | "publish" (19:38:33) | M' built 19:39:04.966; `git push origin "${M}:refs/heads/custom_build"` (19:39:35) | activity `push` (not `force_push`) 19:39:40, `94834763` to `3f09b98d` (first parent of M'); tests.yaml 42281577182 success, one run |
| U4 | "go for U4, dispatch the publish run" (19:56:08) | `gh workflow run release.yaml ... --ref custom_build` (19:56:20) | run 42284002519 success; release published by `github-actions[bot]` 19:58:30 |
| U5a | "go for G6a, push the pre-v1.7.0_gg8 tag" (20:02:53) | `git push origin refs/tags/pre-v1.7.0_gg8` (20:03:07) | new lightweight tag on `94834763` (absent before, per E-28 pre-check) |
| U5b | "Delete sync/v1.7.0 (Recommended)" (AskUserQuestion, 21:09:47) | `git push origin --delete refs/heads/sync/v1.7.0` (21:10:07) | activity `branch_deletion` 21:10:13 from `3d832375` |
| U6 | "Delete both scratch branches" (AskUserQuestion, 21:09:47, its own question naming both branches and the command) | `git push origin --delete refs/heads/scratch/clt-07-client-0.11.0 refs/heads/scratch/clt-07-prebump-0.9.6` (21:10:24) | activity two `branch_deletion` 21:10:28 from `de8c685b` and `939e8992` |

  The E-21 answers (Q1 "Orchestrator, one step per word (Recommended)", Q2 "Today, 2026-11-06 (Recommended)", Q4 "Yes, I want it (Recommended)", Q5 "Enough (Recommended)", Q6 "Stay with it (Recommended)", Q7 "Do not re-run (Recommended)") match the transcript word for word. No force-push appears in the activity log on 2026-11-06; the only `force_push` entries are Dependabot's (2026-10-20) and one from 2024. No subagent ran an origin write. The only subagent ref change is the local U-1 retag.
- **Origin now: closed.** Heads: `custom_build` `3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e` and `main` `bec167d8` (pre-existing, untouched); no `sync/*` and no `scratch/*`. Tags: `v1.7.0_gg8` on `3f09b98d` and `pre-v1.7.0_gg8` on `94834763`, both lightweight. Releases: 4, none a draft. `v1.7.0_gg8` has draft false, prerelease false, target `3f09b98d`, author `github-actions[bot]`, an empty body, and exactly one asset: `clickhouse-kafka-connect-v1.7.0_gg8.zip`, 13572306 bytes, state `uploaded`, uploader `github-actions[bot]` (Bot), digest `sha256:4c04595da17b247bfece9c2d6205d8f5364a067d538efb58276fbbf86c8b4453`, equal to the runner's notice in the dry run and the publish run. Latest release is `v1.7.0_gg8`; the gg7 release is unchanged; 0 open pull requests. Exactly two runs exist on M': one tests.yaml and one release.
- **Release workflow least privilege: closed.** `.github` is unchanged since `94834763`. `release.yaml` at M' declares workflow-level `permissions: contents: read` and, for job `build_release`, `contents: write` and `actions: read`; actions are pinned to full SHAs. The runtime token in both job logs (128106970924, 128120004750) reads `Actions: read`, `Contents: write`, `Metadata: read`. Publishing happens only from `custom_build`, after a green tests.yaml on the SHA and with the tag absent. Neither log contains a token shape.
- **Rollback destroys no data: closed.** The rollback is forward-only: `git switch -c rollback-v1.7.0_gg8`, `git read-tree -u --reset pre-v1.7.0_gg8`, a commit, then a plain push of the new commit or a pull request merged with a merge commit, and the note says "Never force-push". `processing/` and `state/` are unchanged from gg7 to M', which backs the note's "no state format and no table format" statement. No TRUNCATE, DROP or DELETE appears in the note, the gg8 CHANGELOG section or the added FORK-DELTA lines; the only "truncate" hits are Debezium terminology in older released text. Step 1's `read-tree` warning concerns the operator's local working tree and gives a stash or fresh-clone path.
- **Allow-list gate cannot be weakened by a wildcard row: closed.** 17 exact rows, 0 glob characters, enforced by the wildcard rule test and by the compare's stale-row and unallowed checks (T-49-13).
- **No instruction for an agent to act without the user's word: closed.**
  - The runbook prohibits it: `:3` (yolo and `auto_advance` pass no gate), `:5`, `:7`, `:82` ("Never push except on a user word") and C-7 ("never edit `CHANGELOG.md` on the orchestrator's own judgment").
  - So does the bundle: `:3`, `:8`, `:31`, `:37`.
  - The handoffs' Resume sections only say how to record a step.
  - A1 is the one "no word needed" step, and it is read-only. C-1 is a local merge followed by asking the user.
  - A phrase search across the summaries, close record, handoffs, bundle, runbook, merge message, disposition and evidence finds only those prohibitions.

## Informational (not threats)

- **Hygiene false positives:** the 49 default-mode hits in the published scope are the plain-word pattern ("stand", "stand-in"; 48 hits) and one "the reporter" (Kafka's errant-record reporter). All are in older text or in plan-time `49-RESEARCH.md`, which quotes the word as guidance about the helper. None is in a line this phase added to a release document.
- **T-49-04 deviation:** the five FORK-DELTA lines with older identifiers should be listed with the 12 evidence-path occurrences that move at the milestone close.
- **Missing runbook records:** A1's `49-RELEASE-RECORD.md` and the planned final-reads entry (E-32) were not written, and the numbering shifted (E-27 holds the read-back, E-30 is U6), which the runbook allows. The auditor's live reads cover the final state. The 49-05 SUMMARY's evidence-sequence paragraph is stale.
- **Close-out still pending at audit time:** REQUIREMENTS showed RLS-01 to RLS-06 as Pending and ROADMAP left Phase 49 unchecked at `c2a875d8`. The runbook's A2 work (STATE, wording changes, flips) was still to do; the orchestrator does it at `phase.complete 49`.
- **Where G6b and G7 were asked:** both came in one AskUserQuestion call, as two separate questions with separate answers, after the publication was read back. G7 named both branches and the command.
- **Planning config:** the working tree has `mode: yolo` and an uncommitted `auto_advance: true` in `.planning/config.json`. The runbook says neither passes a gate, and the transcript shows none did.
- **Release timestamps:** the GitHub release's `created_at` (19:39:05Z) is the target commit's date, as GitHub defines it (the same pattern as gg7); `published_at` is 19:58:30Z.
- **Local refs:** the keep-alive ref `refs/gsd/release-m-v1.7.0_gg8` (M') and the fetched local tag `v1.7.0_gg8` exist locally only. The local `custom_build` is stale at `3a3a15a9`, never moved.
- **Threat Flags sections:** the 49-01 to 49-04 SUMMARY files have no `## Threat Flags` section; 49-05's reads "None".

## Unregistered Flags

None. No new endpoint, workflow or access path was added (`.github` unchanged). Publishing the `.planning` history to origin was registered (T-49-19) and approved by the user with the live counts (bundle question (3), answer G3).

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-11-06 | 25 | 25 | 0 | gsd-security-auditor |

## Sign-Off

- [x] All threats have a disposition
- [x] Accepted risks documented
- [x] `threats_open: 0` confirmed
- [x] `status: verified`

**Approval:** verified 2026-11-06

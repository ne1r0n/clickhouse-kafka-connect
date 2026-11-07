---
phase: "50"
slug: help-text-partition-close-document-fixes
status: verified
threats_open: 0
asvs_level: 1
created: "2026-11-07"
---

# Phase 50 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| connector config docs to operator | `clickhouseClientInsertTimeoutMs` help text read in the Connect REST API/UI | documentation string only |
| Connect worker to sink task | worker calls `close(partitions)` on rebalance | partition lists, no record data |
| maintainer documents to operators/syncers | CHANGELOG, FORK-DELTA | documentation only |
| local branch to origin | release push is Phase 51's user gate | git refs |

## Threat Register

| Threat ID | Category | Component | Severity | Disposition | Mitigation | Status |
|-----------|----------|-----------|----------|-------------|------------|--------|
| T-50-01 | Tampering | help-text pin, fork-anchors.txt | medium | mitigate | 50-01 SUMMARY/E-02..E-04: pin red first, then green; `50-doc-tool.py same` OK; anchor rows added in fix commit 6e090828; `RETIRED_PHRASES` present in `InsertTimeoutHelpTextPinUnitTest` | closed |
| T-50-02 | Information disclosure | `ClickHouseSinkConfig` help text | low | mitigate | `SourcePlanningIdGuardUnitTest` green in the E-04 and E-09 gates | closed |
| T-50-03 | Repudiation | red-first claim | low | mitigate | red-run commit e055bdc1 precedes fix commit 6e090828 (E-01, E-02) | closed |
| T-50-04 | Denial of service | `ClickHouseSinkTask.close(partitions)` | medium | mitigate | `} finally {` at ClickHouseSinkTask.java:167 and :192 on HEAD; three red-first cases now green (commit 9ec75501) | closed |
| T-50-05 | Tampering | fork-anchors.txt, `ClickHouseSinkTaskStopUnitTest` | medium | mitigate | anchors mirror rows=225 bad=0; pin diff is additions only (143 insertions, 0 deletions) | closed |
| T-50-06 | Repudiation | FORK-DELTA item 13 | low | mitigate | item 13 edited from `50-doc-edits.json`, E-07 | closed |
| T-50-07 | Information disclosure | CHANGELOG/FORK-DELTA added lines | medium | mitigate | strict hygiene scan 0 hits on added lines (E-08); no host, DSN or credential | closed |
| T-50-08 | Repudiation | #870 rollback consequence | medium | mitigate | CHANGELOG gg9 section states the rollback consequence (2^40) and `same` check OK | closed |
| T-50-09 | Tampering | gg9 publication wording | low | mitigate | gg9 wording has no SHA, future tense or `Unreleased` in FORK-DELTA (E-08 python check) | closed |
| T-50-10 | Elevation of privilege | `git push` to origin | high | mitigate | `git ls-remote origin` shows no `sync/v1.7.0` branch and no `v1.7.0_gg9` tag (checked 2026-11-07) | closed |
| T-50-11 | Tampering | gate results | medium | mitigate | `--rerun` and cleared result dirs per E-09; counts matched XML snapshots | closed |
| T-50-SC | Tampering | package installs | high | accept | no package installed or changed in this phase | closed |

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-50-01 | T-50-SC | No dependency changes in this phase | plan register (T-50-SC) | 2026-11-07 |

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-11-07 | 12 | 12 | 0 | orchestrator (L1 grep-depth short-circuit) |

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer)
- [x] Accepted risks documented in Accepted Risks Log
- [x] `threats_open: 0` confirmed
- [x] `status: verified` set in frontmatter

**Approval:** verified 2026-11-07

# Requirements: ClickHouse Kafka Connect — `custom_build` Fork

**Defined:** 2026-11-07
**Milestone:** v1.7.0_gg9 #870 Fix Release
**Core Value:** Every behavior the fork adds on top of upstream is pinned by an automated test that passes against ClickHouse `latest` with client V2, so the fork can be changed or rebased without silently breaking production pipelines.

## v1 Requirements

### The #870 fix

- [x] **FIX-01**: The monotonic MySQL `_version` fix (upstream #870, quick task 261107-2v4) is described in CHANGELOG and FORK-DELTA with its upstream reference, and its pins pass on the release tip.

### Insert timeout help text (client V2 only)

- [x] **TMO-01**: The help text of `clickhouseClientInsertTimeoutMs` states the progress-after-send limit together with its `async=false` scope.
- [x] **TMO-02**: The help text no longer says ClickHouse drops duplicates unconditionally; it states the condition under which it does. A test pins both clauses.

### Lifecycle

- [x] **LIF-01**: `close(partitions)` reaches its cleanup in a `finally` when an earlier step throws, pinned by a Docker-free test.

### Documents

- [x] **DOC-01**: FORK-DELTA lines 5 and 318 and the INT-9 wording describe `v1.7.0_gg8` as published and `v1.7.0_gg9` accurately.
- [x] **DOC-02**: The five FORK-DELTA lines that carry older planning identifiers are reworded without them.

### Review

- [ ] **REV-01**: A fresh reviewer reads the WR-20/WR-21 fixes (`315f5de1`) and every gg9 change; each finding is fixed or recorded with a reason.

### Release

- [ ] **REL-01**: `VERSION` is `v1.7.0_gg9` and CHANGELOG has a gg9 entry.
- [x] **REL-02**: The full `test` suite and `integrationTest` pass on the release tip, or each failure is attributed with evidence.
- [ ] **REL-03**: `origin/custom_build` is merged into `sync/v1.7.0` (never a rebase), the push happens only after the user's explicit word, and CI is green on the published SHA.

## Future Requirements

Not scheduled: the `keepFirst` idiom in `stop()`, the first-put matrix through `putDirect`, the JSON route wrapping of non-Jackson `IOException`s, backlog P1–P16, the Confluent `7.9.1-ccs` question.

## Out of Scope

| Feature | Reason |
|---------|--------|
| Anything about client V1 | V1 is obsolete and will be removed |
| Backlog P1–P16, Confluent `7.9.1-ccs` | Not quick, not critical; keeps the milestone short |
| Red upstream-inherited nightly on `main` | Inherited from upstream, not caused by the fork |
| New connector features | Release milestone only |

## Traceability

| Requirement | Phase | Status |
|-------------|-------|--------|
| FIX-01 | Phase 50 | Complete |
| TMO-01 | Phase 50 | Complete |
| TMO-02 | Phase 50 | Complete |
| LIF-01 | Phase 50 | Complete |
| DOC-01 | Phase 50 | Complete |
| DOC-02 | Phase 50 | Complete |
| REV-01 | Phase 51 | Pending |
| REL-01 | Phase 51 | Pending |
| REL-02 | Phase 51 | Complete |
| REL-03 | Phase 51 | Pending |

**Coverage:**
- v1 requirements: 10 total (the count read 9 when the requirements were defined; the list holds 10 IDs)
- Mapped to phases: 10
- Unmapped: 0 ✓

---
*Requirements defined: 2026-11-07*
*Traceability filled: 2026-11-07, at the creation of the `v1.7.0_gg9` roadmap (Phases 50-51)*

#!/usr/bin/env bash
# Dry-run merge and rollback rehearsal for v1.7.0_gg9. There is no operator note: the rollback consequence is
# stated in CHANGELOG.md and docs/FORK-DELTA.md, so this rehearses the mechanical rollback to the published gg8 tip.
#
# Usage, from the repository root:
#   bash 51-rehearse.sh merge <TIP> <WORKDIR> [<MESSAGE_FILE>]   (dry-run merge D of TIP onto the published gg8 tip)
#   bash 51-rehearse.sh at <COMMIT> <WORKDIR>                    (the same checks on an existing commit, for M')
# Environment: MODE=attr (default) or MODE=plain.
#
# It prints one key=value line per fact and ends with `rehearsal: PASS` (exit 0) or
# `rehearsal: FAIL <keys>` (exit 1); a usage error prints `USAGE ERROR: ...` and exits 2.
# It never pushes, fetches or tags, and never touches the main worktree's HEAD, index or files.
set -uo pipefail

GG8=3f09b98da90eabd7875ed1bf4e590dcc7aa77b5e
PRE_TAG=pre-v1.7.0_gg9
CONVERTOR=src/main/java/com/clickhouse/kafka/connect/sink/data/convert/DebeziumRecordConvertor.java
RULE_MARKER=BINLOG_POS_BITS
ALLOWLIST_PATH=.planning/scripts/confluent-archive-allowlist-v1.7.0_gg9.txt

usage_error() {
  printf 'USAGE ERROR: %s\n' "$1"
  exit 2
}

join_lines() {
  local joined
  joined=$(printf '%s\n' "$1" | paste -sd '|' - | sed 's/|/; /g')
  if [ -z "${joined}" ]; then printf 'clean'; else printf '%s' "${joined}"; fi
}

[ "$#" -ge 3 ] || usage_error "bash 51-rehearse.sh merge <TIP> <WORKDIR> [<MESSAGE_FILE>] | at <COMMIT> <WORKDIR>"
SUB=$1
ARG=$2
WORKDIR=$3
MSGFILE=${4:-}
case "${SUB}" in
  merge) [ "$#" -le 4 ] || usage_error "merge takes <TIP> <WORKDIR> [<MESSAGE_FILE>]" ;;
  at) [ "$#" -eq 3 ] || usage_error "at takes <COMMIT> <WORKDIR>" ;;
  *) usage_error "the first argument is merge or at" ;;
esac
MODE=${MODE:-attr}
case "${MODE}" in attr | plain) ;; *) usage_error "MODE is attr or plain" ;; esac

MAIN_ROOT=$(git rev-parse --show-toplevel 2>/dev/null) || usage_error "run it inside the repository"
[ ! -e "${WORKDIR}" ] || usage_error "${WORKDIR} already exists"
PRE=$(git rev-parse --verify "${PRE_TAG}^{commit}" 2>/dev/null) || usage_error "${PRE_TAG} does not resolve to a commit"
[ "${PRE}" = "${GG8}" ] || usage_error "${PRE_TAG} names ${PRE}, not the published gg8 tip ${GG8}"
TARGET=$(git rev-parse --verify "${ARG}^{commit}" 2>/dev/null) || usage_error "${ARG} does not resolve to a commit"
if [ -n "${MSGFILE}" ]; then
  case "${MSGFILE}" in /*) ;; *) MSGFILE="$(pwd)/${MSGFILE}" ;; esac
  [ -f "${MSGFILE}" ] || usage_error "message file ${MSGFILE} is not readable"
fi
case "${WORKDIR}" in /*) ;; *) WORKDIR="$(pwd)/${WORKDIR}" ;; esac

export GIT_AUTHOR_NAME=rehearsal GIT_COMMITTER_NAME=rehearsal
export GIT_AUTHOR_EMAIL=rehearsal@example.invalid GIT_COMMITTER_EMAIL=rehearsal@example.invalid
ATTR=""
if [ "${MODE}" = attr ]; then
  EMPTY_TREE=$(git hash-object -t tree /dev/null)
  ATTR="--attr-source=${EMPTY_TREE}"
fi
WT="${WORKDIR}/d"

cleanup() {
  cd "${MAIN_ROOT}" 2>/dev/null || true
  if [ -d "${WT}" ]; then
    git worktree remove --force "${WT}" >/dev/null 2>&1 || true
  fi
  git worktree prune >/dev/null 2>&1 || true
}
trap cleanup EXIT

FAILED=""
fact() {
  printf '%s=%s\n' "$1" "$2"
}
need() {
  # need KEY ACTUAL EXPECTED
  if [ "$2" != "$3" ]; then FAILED="${FAILED}${FAILED:+ }$1"; fi
}

mkdir -p "${WORKDIR}" || usage_error "cannot create ${WORKDIR}"
fact mode "${MODE}"

if [ "${SUB}" = merge ]; then
  git worktree add --detach "${WT}" "${GG8}" >/dev/null 2>&1 || { fact worktree_add failed; printf 'rehearsal: FAIL worktree_add\n'; exit 1; }
  cd "${WT}" || exit 1
  if [ -n "${MSGFILE}" ]; then
    git ${ATTR} merge --no-ff -F "${MSGFILE}" "${TARGET}" >"${WORKDIR}/merge.out" 2>&1
  else
    git ${ATTR} merge --no-ff -m "Dry-run merge of ${TARGET} onto v1.7.0_gg8" "${TARGET}" >"${WORKDIR}/merge.out" 2>&1
  fi
  MERGE_EXIT=$?
  START=$(git rev-parse HEAD)
  PARENTS=$(git rev-list --parents -n 1 HEAD | cut -d' ' -f2-)
  if git diff --quiet HEAD "${TARGET}"; then TREE_EQ=yes; else TREE_EQ=no; fi
  fact start_commit "${START}"
  fact merge_exit "${MERGE_EXIT}"
  fact d_commit "${START}"
  fact d_parents "${PARENTS}"
  fact d_tree_equal "${TREE_EQ}"
  fact d_subject "$(git log -1 --format=%s HEAD)"
  need merge_exit "${MERGE_EXIT}" 0
  need d_tree_equal "${TREE_EQ}" yes
  need d_parents "${PARENTS}" "${GG8} ${TARGET}"
else
  git worktree add --detach "${WT}" "${TARGET}" >/dev/null 2>&1 || { fact worktree_add failed; printf 'rehearsal: FAIL worktree_add\n'; exit 1; }
  cd "${WT}" || exit 1
  START=${TARGET}
  fact start_commit "${START}"
fi

D_VERSION=$(tr -d '[:space:]' <VERSION)
if [ -e .gsd-ws-arg ]; then NO_WS=no; else NO_WS=yes; fi
if [ -e "${ALLOWLIST_PATH}" ]; then ALLOW=yes; else ALLOW=no; fi
if grep -q "${RULE_MARKER}" "${CONVERTOR}"; then TIP_RULE=yes; else TIP_RULE=no; fi
TAGS=$(git tag --merged HEAD --list 'v*')
BASELINE=$(printf '%s\n' "${TAGS}" | python3 -I .github/scripts/baseline_tag.py "${D_VERSION}" 2>/dev/null)
STATUS_BEFORE=$(join_lines "$(git status --porcelain)")
fact d_version "${D_VERSION}"
fact d_no_gsd_ws_arg "${NO_WS}"
fact d_allowlist_present "${ALLOW}"
fact d_baseline_tag "${BASELINE}"
fact d_rule_present "${TIP_RULE}"
fact d_status_before_rollback "${STATUS_BEFORE}"
need d_version "${D_VERSION}" v1.7.0_gg9
need d_baseline_tag "${BASELINE}" v1.7.0_gg8
need d_allowlist_present "${ALLOW}" yes
need d_rule_present "${TIP_RULE}" yes

# The rollback: restore the tree of the rollback tag with one commit, on top of the commit under test.
git read-tree -u --reset "${PRE_TAG}" >"${WORKDIR}/rollback.out" 2>&1
READ_EXIT=$?
git commit -q -m "Roll back to ${PRE_TAG}" >>"${WORKDIR}/rollback.out" 2>&1
COMMIT_EXIT=$?
ROLLBACK_COMMIT=$(git rev-parse HEAD)
STATUS_AFTER_RAW=$(git status --porcelain)
STATUS_AFTER=$(join_lines "${STATUS_AFTER_RAW}")
if printf '%s\n' "${STATUS_AFTER_RAW}" | grep -q 'gradlew\.bat'; then BAT=yes; else BAT=no; fi
R_VERSION=$(tr -d '[:space:]' <VERSION)
if grep -q "${RULE_MARKER}" "${CONVERTOR}"; then R_RULE=yes; else R_RULE=no; fi
if [ -e "${ALLOWLIST_PATH}" ]; then R_ALLOW=yes; else R_ALLOW=no; fi
if git diff --quiet HEAD "${PRE_TAG}"; then TREE_TAG=yes; else TREE_TAG=no; fi
fact rollback_read_tree_exit "${READ_EXIT}"
fact rollback_commit_exit "${COMMIT_EXIT}"
fact rollback_commit "${ROLLBACK_COMMIT}"
fact rollback_status_after "${STATUS_AFTER}"
fact gradlew_bat_trap "${BAT}"
fact rollback_version "${R_VERSION}"
fact rollback_rule_present "${R_RULE}"
fact rollback_allowlist_present "${R_ALLOW}"
fact rollback_tree_equals_tag "${TREE_TAG}"
need rollback_read_tree_exit "${READ_EXIT}" 0
need rollback_commit_exit "${COMMIT_EXIT}" 0
need rollback_status_after "${STATUS_AFTER}" clean
need gradlew_bat_trap "${BAT}" no
need rollback_version "${R_VERSION}" v1.7.0_gg8
need rollback_rule_present "${R_RULE}" no
need rollback_allowlist_present "${R_ALLOW}" no
need rollback_tree_equals_tag "${TREE_TAG}" yes

git ${ATTR} revert --no-edit "${ROLLBACK_COMMIT}" >"${WORKDIR}/revert.out" 2>&1
REVERT_EXIT=$?
if git diff --quiet HEAD "${START}"; then REVERT_TREE=yes; else REVERT_TREE=no; fi
fact revert_exit "${REVERT_EXIT}"
fact revert_restores_tree "${REVERT_TREE}"
need revert_exit "${REVERT_EXIT}" 0
need revert_restores_tree "${REVERT_TREE}" yes

cd "${MAIN_ROOT}" || exit 1
git worktree remove --force "${WT}" >/dev/null 2>&1
git worktree prune >/dev/null 2>&1
if [ ! -e "${WT}" ]; then CLEANED=yes; else CLEANED=no; fi
fact rehearsal_cleaned "${CLEANED}"
need rehearsal_cleaned "${CLEANED}" yes

if [ -z "${FAILED}" ]; then
  printf 'rehearsal: PASS\n'
  exit 0
fi
printf 'rehearsal: FAIL %s\n' "${FAILED}"
exit 1

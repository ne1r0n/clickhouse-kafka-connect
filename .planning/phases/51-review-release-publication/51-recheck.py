#!/usr/bin/env python3
"""Read-only origin and upstream recheck block for the v1.7.0_gg9 release (Phase 51). Run it with `python3 -I`.

Usage, from the repository root:
  python3 -I 51-recheck.py [--branch BRANCH] [--expect KEY=VALUE | KEY~TEXT | KEY^TEXT ...]

It prints one `key: value` line per fact and ends with `recheck: OK` (exit 0) or `recheck: FAIL <keys>`
(exit 1, a named --expect did not hold); exit 2 on a usage or command error. BRANCH defaults to
`sync/v1.7.0`. It only runs reads: `git ls-remote`, `git rev-list`, `git rev-parse`, `git tag -l` and
`gh api` GET calls. It never fetches, pushes, tags, dispatches or writes a file, and prints no token.
The orchestrator and the executors run it at every point the plans name; the value of each key is
compared with the expectation the plan states for that point. Written at plan time; never edited by
an executor.
"""
import re
import subprocess
import sys

ORIGIN_REPO = "ne1r0n/clickhouse-kafka-connect"
UPSTREAM_REPO = "ClickHouse/clickhouse-kafka-connect"
UPSTREAM_PRS = (861, 855, 854, 788)
SHORT = 8


def run(*cmd):
    try:
        done = subprocess.run(cmd, capture_output=True, check=True, text=True)
    except (OSError, subprocess.CalledProcessError) as err:
        print("USAGE ERROR: %s failed: %s" % (" ".join(cmd[:3]), err))
        sys.exit(2)
    return done.stdout


def refs(text):
    pairs = [line.split("\t") for line in text.split("\n") if line]
    return "; ".join("%s %s" % (sha[:SHORT], ref) for sha, ref in sorted(pairs, key=lambda p: p[1])) or "none"


def newest_tag(text):
    best = None
    for line in text.split("\n"):
        match = re.search(r"refs/tags/v(\d+)\.(\d+)\.(\d+)$", line)
        if match:
            key = tuple(int(g) for g in match.groups())
            if best is None or key > best[0]:
                best = (key, "v%d.%d.%d" % key)
    return best[1] if best else "none"


def gh(path, jq):
    return run("gh", "api", path, "--jq", jq).strip()


def facts(branch):
    out = {}
    out["branch"] = branch
    head = run("git", "ls-remote", "origin", "refs/heads/custom_build").split("\t")[0]
    out["origin_custom_build"] = head or "none"
    out["origin_tracking"] = run("git", "rev-parse", "origin/custom_build").strip()
    out["left_right"] = run("git", "rev-list", "--left-right", "--count", "origin/custom_build..." + branch).strip().replace("\t", " ")
    left = run("git", "rev-list", "origin/custom_build", "--not", branch).split()
    out["left_commits"] = "; ".join(sha[:SHORT] for sha in left) or "none"
    out["unpublished_commits"] = run("git", "rev-list", "--count", branch, "--not", "--remotes=origin").strip()
    out["origin_heads"] = refs(run("git", "ls-remote", "--heads", "origin"))
    out["origin_sync_scratch_heads"] = refs(run("git", "ls-remote", "--heads", "origin", "sync/*", "scratch/*"))
    out["origin_release_tags"] = refs(run("git", "ls-remote", "--tags", "origin", "v1.7.0_gg9*", "pre-v1.7.0_gg9*"))
    out["local_release_tags"] = "; ".join(run("git", "tag", "-l", "v1.7.0_gg9", "pre-v1.7.0_gg9").split()) or "none"
    out["upstream_main"] = run("git", "ls-remote", "upstream", "refs/heads/main").split("\t")[0] or "none"
    out["upstream_newest_tag"] = newest_tag(run("git", "ls-remote", "--tags", "--refs", "upstream", "v*"))
    for number in UPSTREAM_PRS:
        out["upstream_pr_%d" % number] = gh(
            "repos/%s/pulls/%d" % (UPSTREAM_REPO, number),
            '"\\(.state) merged=\\(.merged) \\(.head.sha[0:8])"')
    out["origin_open_prs"] = gh(
        "repos/%s/pulls?state=open&per_page=50" % ORIGIN_REPO,
        '[.[] | "\\(.number) \\(.head.sha[0:8])"] | sort | join("; ")') or "none"
    return out


def main(argv):
    branch = "sync/v1.7.0"
    expects = []
    at = 0
    while at < len(argv):
        if argv[at] == "--branch" and at + 1 < len(argv):
            branch = argv[at + 1]
            at += 2
        elif argv[at] == "--expect":
            at += 1
            while at < len(argv) and not argv[at].startswith("--"):
                expects.append(argv[at])
                at += 1
        else:
            print("USAGE ERROR: unexpected argument %r" % argv[at])
            return 2
    values = facts(branch)
    for key, value in values.items():
        print("%s: %s" % (key, value))
    failed = []
    for expr in expects:
        match = re.fullmatch(r"([a-z0-9_]+)([=~^])(.*)", expr, re.S)
        if not match:
            print("USAGE ERROR: bad --expect %r" % expr)
            return 2
        key, op, want = match.groups()
        got = values.get(key)
        ok = got is not None and ((op == "=" and got == want) or (op == "~" and want in got) or (op == "^" and got.startswith(want)))
        if not ok:
            failed.append(key)
            print("FAIL recheck: %s is %r, expected %s%s" % (key, got, op, want))
    print("recheck: OK" if not failed else "recheck: FAIL " + " ".join(failed))
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""Read-only recount of the upstream-versus-fork `src/main` file classes for docs/FORK-DELTA.md (Phase 51).

Usage, from the repository root:  python3 -I 51-fd-recount.py REF [REF ...]
          python3 -I 51-fd-recount.py --expect KEY=N [KEY=N ...] -- REF

For each REF (a tag or a commit) it compares every `src/main` file present at upstream `v1.7.0` with
the same file at REF and prints one line:
  REF present=<files at v1.7.0> identical=<byte-identical> import_only=<differ only in import lines
  and blank lines> modified=<carry other changes> new=<files only at REF> deleted=<files only at
  v1.7.0> differ=<import_only+modified+new+deleted>
`modified` plus `new` is the number of files that carry fork logic. It never writes a file and only
runs `git show` and `git ls-tree`. Exit 0 when every --expect matches (or none is given), 1 when one
differs, 2 on a usage or git error. Written at plan time; executors never edit it.
"""
import subprocess
import sys

BASE = "v1.7.0"
ROOT = "src/main"


def git(*args):
    try:
        return subprocess.run(["git", *args], capture_output=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError) as err:
        sys.stderr.write("git %s failed: %s\n" % (" ".join(args), err))
        sys.exit(2)


def files(ref):
    out = git("ls-tree", "-r", "--name-only", ref, "--", ROOT).decode()
    return {line for line in out.split("\n") if line}


def significant(blob):
    return [ln for ln in blob.decode().splitlines() if ln.strip() and not ln.startswith("import ")]


def count(ref, base_files):
    cur = files(ref)
    identical = import_only = modified = 0
    for name in sorted(base_files & cur):
        a = git("show", "%s:%s" % (BASE, name))
        b = git("show", "%s:%s" % (ref, name))
        if a == b:
            identical += 1
        elif significant(a) == significant(b):
            import_only += 1
        else:
            modified += 1
    new = len(cur - base_files)
    deleted = len(base_files - cur)
    return {"present": len(base_files), "identical": identical, "import_only": import_only,
            "modified": modified, "new": new, "deleted": deleted,
            "differ": import_only + modified + new + deleted}


def main(argv):
    expect = {}
    if "--expect" in argv:
        at = argv.index("--expect")
        if "--" not in argv[at:]:
            sys.stderr.write("usage: --expect KEY=N ... -- REF\n")
            return 2
        stop = argv.index("--", at)
        for token in argv[at + 1:stop]:
            key, _, value = token.partition("=")
            if not value.isdigit():
                sys.stderr.write("bad --expect %r\n" % token)
                return 2
            expect[key] = int(value)
        argv = argv[:at] + argv[stop + 1:]
    if not argv:
        sys.stderr.write("usage: 51-fd-recount.py REF [REF ...]\n")
        return 2
    base_files = files(BASE)
    status = 0
    for ref in argv:
        result = count(ref, base_files)
        print("%s %s" % (ref, " ".join("%s=%d" % (k, v) for k, v in result.items())))
        for key, want in expect.items():
            if result.get(key) != want:
                print("FAIL recount: %s is %s, expected %d" % (key, result.get(key), want))
                status = 1
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

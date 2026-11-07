#!/usr/bin/env python3
"""Plan-time edit and check helper for Phase 50 (help text, close(partitions), documents).

Written at plan time so the exact strings of the phase live in one machine-readable file
(50-doc-edits.json) and the plans' <verify> blocks stay short. Run it with `python3 -I` from the
repository root. Only `apply` writes, and only the files its keys name; every other subcommand is
read-only. `same` and `ids` read committed blobs with `git show REV:PATH`.

Edit file layout (50-doc-edits.json): {"KEY": {"file": "repo/relative/path", "ops": [OP, ...]}};
an OP is {"op": "replace", "old": S, "new": S}, {"op": "append", "text": S} or
{"op": "prepend", "text": S}. A replace needs exactly one occurrence of `old` when applied.

Subcommands (exit 0 = every check holds, 1 = a check failed, 2 = usage or unreadable input):
  apply JSON KEY...            apply the ops of each KEY, in order, to the working-tree files;
                               nothing is written when any op of any KEY fails
  check JSON KEY...            working tree: every replace has `new` exactly once and `old` zero
                               times (the old check is skipped when old is inside new); every
                               append text occurs exactly once; every prepend text starts the file
  same REV JSON KEY...         for each file the KEYs name: the working-tree file is byte-identical
                               to `git show REV:file` with the ops of those KEYs applied in order
  ids BASE NEW [--only K...]   planning-identifier scope check of docs/FORK-DELTA.md between BASE
                               (a git rev) and NEW (a git rev, or @PATH for a working-tree file):
                               each selected paragraph of FIVE has zero identifier hits in NEW and
                               keeps every number and every identifier-free backtick span it had in
                               BASE; each unselected paragraph of FIVE keeps its BASE hits exactly;
                               every other line of the file keeps the BASE hit multiset exactly
                               (no identifier lost, none added). K defaults to all of FIVE.

The identifier pattern is the frozen gg8 `49-id-scan.py` pattern; `ids` refuses to run unless that
script is present with md5 0922b7a9ab304cb8a77f181798827ed6 and carries the same pattern text.
"""
import collections
import hashlib
import json
import re
import subprocess
import sys

FROZEN_SCAN = ".planning/milestones/v1.7.0_gg8-phases/49-release-publication/49-id-scan.py"
FROZEN_MD5 = "0922b7a9ab304cb8a77f181798827ed6"
PATTERN_SRC_1 = r'r"\.planning|\bPhase [0-9]+|\b[A-Z]{2,6}-[0-9]{2}\b|\bFUT-[0-9]+|\b[DLREFT]-[0-9]{1,3}\b"'
PATTERN_SRC_2 = r'r"|[0-9]{2}-(?:REVIEW|RESEARCH|COMMAND-EVIDENCE)"'
PATTERN = re.compile(
    r"\.planning|\bPhase [0-9]+|\b[A-Z]{2,6}-[0-9]{2}\b|\bFUT-[0-9]+|\b[DLREFT]-[0-9]{1,3}\b"
    r"|[0-9]{2}-(?:REVIEW|RESEARCH|COMMAND-EVIDENCE)"
)
DOC = "docs/FORK-DELTA.md"
FIVE = collections.OrderedDict([
    ("row48", "| A serialization failure in the RowBinary record loop"),
    ("row55", "| Discovery matches a column or Tuple element under its raw identifier"),
    ("item13", "**13. A stopping task closes the helper clients it holds"),
    ("item14", "**14. The insert timeout now bounds"),
    ("item17", "**17. Retriable `DataException` cases are redelivered"),
])
BACKTICK = re.compile(r"`[^`\n]*`")
NUMBER = re.compile(r"\d+(?:\.\d+)*")


def die(msg):
    print("USAGE ERROR: " + msg)
    sys.exit(2)


def read_file(path):
    try:
        with open(path, encoding="utf-8", newline="") as fh:
            return fh.read()
    except OSError as exc:
        die("cannot read %s: %s" % (path, exc))


def write_file(path, text):
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


def git_show(rev, path):
    try:
        done = subprocess.run(["git", "show", "%s:%s" % (rev, path)], capture_output=True, check=True)
    except (OSError, subprocess.CalledProcessError) as exc:
        die("git show %s:%s failed: %s" % (rev, path, exc))
    return done.stdout.decode("utf-8")


def load_edits(path, keys):
    try:
        data = json.loads(read_file(path))
    except ValueError as exc:
        die("cannot parse %s: %s" % (path, exc))
    if not keys:
        die("no KEY given")
    for key in keys:
        if key not in data:
            die("unknown key %s" % key)
    return data


def apply_ops(text, ops, label):
    for index, op in enumerate(ops, start=1):
        kind = op.get("op")
        if kind == "replace":
            count = text.count(op["old"])
            if count != 1:
                return None, "%s op %d: old occurs %d times, expected 1" % (label, index, count)
            text = text.replace(op["old"], op["new"])
        elif kind == "append":
            if not text.endswith("\n"):
                return None, "%s op %d: file does not end with a newline" % (label, index)
            text = text + op["text"]
        elif kind == "prepend":
            text = op["text"] + text
        else:
            return None, "%s op %d: unknown op %r" % (label, index, kind)
    return text, None


def files_in_order(data, keys):
    order = []
    for key in keys:
        if data[key]["file"] not in order:
            order.append(data[key]["file"])
    return order


def cmd_apply(args):
    if len(args) < 2:
        die("apply JSON KEY...")
    data = load_edits(args[0], args[1:])
    results = {}
    for name in files_in_order(data, args[1:]):
        text = read_file(name)
        for key in args[1:]:
            if data[key]["file"] != name:
                continue
            text, err = apply_ops(text, data[key]["ops"], key)
            if err:
                print("FAIL apply: " + err + " (nothing written)")
                return 1
        results[name] = text
    for name, text in results.items():
        write_file(name, text)
        print("applied: %s" % name)
    print("OK apply: %s" % " ".join(args[1:]))
    return 0


def cmd_check(args):
    if len(args) < 2:
        die("check JSON KEY...")
    data = load_edits(args[0], args[1:])
    bad = 0
    for key in args[1:]:
        text = read_file(data[key]["file"])
        for index, op in enumerate(data[key]["ops"], start=1):
            kind = op.get("op")
            if kind == "replace":
                if text.count(op["new"]) != 1:
                    print("FAIL check: %s op %d: new occurs %d times" % (key, index, text.count(op["new"])))
                    bad += 1
                if op["old"] not in op["new"] and text.count(op["old"]) != 0:
                    print("FAIL check: %s op %d: old still occurs %d times" % (key, index, text.count(op["old"])))
                    bad += 1
            elif kind == "append":
                if text.count(op["text"]) != 1:
                    print("FAIL check: %s op %d: appended text occurs %d times" % (key, index, text.count(op["text"])))
                    bad += 1
            elif kind == "prepend":
                if not text.startswith(op["text"]):
                    print("FAIL check: %s op %d: file does not start with the prepended text" % (key, index))
                    bad += 1
            else:
                die("%s op %d: unknown op %r" % (key, index, kind))
    print("%s check: %s" % ("OK" if bad == 0 else "FAIL", " ".join(args[1:])))
    return 0 if bad == 0 else 1


def cmd_same(args):
    if len(args) < 3:
        die("same REV JSON KEY...")
    rev, keys = args[0], args[2:]
    data = load_edits(args[1], keys)
    bad = 0
    for name in files_in_order(data, keys):
        text = git_show(rev, name)
        for key in keys:
            if data[key]["file"] != name:
                continue
            text, err = apply_ops(text, data[key]["ops"], key)
            if err:
                print("FAIL same: %s: %s" % (name, err))
                bad += 1
                break
        if text is None:
            continue
        actual = read_file(name)
        if actual == text:
            print("same: %s identical" % name)
        else:
            want, got = text.split("\n"), actual.split("\n")
            line = next((i + 1 for i in range(min(len(want), len(got))) if want[i] != got[i]), min(len(want), len(got)) + 1)
            print("FAIL same: %s differs from %s plus the planned ops (first differing line %d)" % (name, rev, line))
            bad += 1
    print("%s same: %s" % ("OK" if bad == 0 else "FAIL", " ".join(keys)))
    return 0 if bad == 0 else 1


def frozen_pattern_ok():
    try:
        with open(FROZEN_SCAN, "rb") as fh:
            raw = fh.read()
    except OSError as exc:
        die("cannot read %s: %s" % (FROZEN_SCAN, exc))
    if hashlib.md5(raw).hexdigest() != FROZEN_MD5:
        die("%s md5 is not %s" % (FROZEN_SCAN, FROZEN_MD5))
    src = raw.decode("utf-8")
    if PATTERN_SRC_1 not in src or PATTERN_SRC_2 not in src:
        die("the frozen scan's pattern text differs from this helper's")


def paragraph_lines(lines):
    found = {}
    for key, prefix in FIVE.items():
        hit = [i for i, line in enumerate(lines) if line.startswith(prefix)]
        if len(hit) != 1:
            return None, "paragraph %s (%r) starts %d lines" % (key, prefix, len(hit))
        found[key] = hit[0]
    return found, None


def tokens(line):
    kept = []
    def drop_hit_spans(match):
        span = match.group(0)
        if PATTERN.search(span):
            return " "
        kept.append(span)
        return " "
    text = BACKTICK.sub(drop_hit_spans, line)
    text = PATTERN.sub(" ", text)
    return set(NUMBER.findall(text)) | set(kept)


def cmd_ids(args):
    if len(args) < 2:
        die("ids BASE NEW [--only K...]")
    base_rev, new_spec = args[0], args[1]
    selected = list(FIVE)
    if len(args) > 2:
        if args[2] != "--only" or len(args) == 3:
            die("ids BASE NEW [--only K...]")
        selected = args[3:]
        for key in selected:
            if key not in FIVE:
                die("unknown paragraph %s (one of %s)" % (key, ", ".join(FIVE)))
    frozen_pattern_ok()
    base = git_show(base_rev, DOC).split("\n")
    new = (read_file(new_spec[1:]) if new_spec.startswith("@") else git_show(new_spec, DOC)).split("\n")
    pb, err = paragraph_lines(base)
    if err:
        print("FAIL ids: base: " + err)
        return 1
    pn, err = paragraph_lines(new)
    if err:
        print("FAIL ids: new: " + err)
        return 1
    bad = 0
    for key in FIVE:
        bh = PATTERN.findall(base[pb[key]])
        nh = PATTERN.findall(new[pn[key]])
        if key in selected:
            if nh:
                print("FAIL ids: %s keeps %d identifier hits: %s" % (key, len(nh), ", ".join(nh)))
                bad += 1
            lost = sorted(tokens(base[pb[key]]) - tokens(new[pn[key]]))
            if lost:
                print("FAIL ids: %s lost %d numbers or backtick spans: %s" % (key, len(lost), " | ".join(lost)))
                bad += 1
            print("ids: %s selected base_hits=%d new_hits=%d lost_tokens=%d" % (key, len(bh), len(nh), len(lost)))
        else:
            if collections.Counter(bh) != collections.Counter(nh):
                print("FAIL ids: unselected %s changed its identifiers" % key)
                bad += 1
            print("ids: %s unselected base_hits=%d new_hits=%d" % (key, len(bh), len(nh)))
    skip_b, skip_n = set(pb.values()), set(pn.values())
    ob = collections.Counter(h for i, l in enumerate(base) if i not in skip_b for h in PATTERN.findall(l))
    on = collections.Counter(h for i, l in enumerate(new) if i not in skip_n for h in PATTERN.findall(l))
    if ob != on:
        print("FAIL ids: outside the five paragraphs added %s, removed %s" % (
            sorted((on - ob).elements()), sorted((ob - on).elements())))
        bad += 1
    total_b = sum(len(PATTERN.findall(l)) for l in base)
    total_n = sum(len(PATTERN.findall(l)) for l in new)
    print("ids: base_hits=%d new_hits=%d outside_equal=%s" % (total_b, total_n, "yes" if ob == on else "no"))
    print("%s ids" % ("OK" if bad == 0 else "FAIL"))
    return 0 if bad == 0 else 1


def main(argv):
    if not argv:
        die("subcommand: apply, check, same or ids")
    table = {"apply": cmd_apply, "check": cmd_check, "same": cmd_same, "ids": cmd_ids}
    if argv[0] not in table:
        die("unknown subcommand %s" % argv[0])
    return table[argv[0]](argv[1:])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

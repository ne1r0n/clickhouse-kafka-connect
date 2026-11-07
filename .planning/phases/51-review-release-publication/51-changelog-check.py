#!/usr/bin/env python3
"""Read-only gate for the 1.7.0_gg9 section of CHANGELOG.md (Phase 51, REL-01). Run it with `python3 -I`.

It never writes a file and never runs git; the plan's shell commands pass it the published
v1.7.0_gg8 copy of the file (`git show v1.7.0_gg8:CHANGELOG.md > FILE`).

Usage, from the repository root:
  python3 -I 51-changelog-check.py check NEW OLD --heading unreleased|YYYY-MM-DD [--require TOKEN ...]

Checks (exit 0 = all hold, 1 = a check failed, 2 = usage or unreadable input):
  * line 1 of NEW is `# 1.7.0_gg9, Unreleased` (--heading unreleased) or `# 1.7.0_gg9, <date>`;
  * NEW ends with "\\n" + OLD, so every released section is byte-identical to the gg8 copy;
  * the gg9 section (up to the `# 1.7.0_gg8, ` heading) has the headings `## Bug Fixes` and
    `## Improvements`, in that order, and no other `## ` heading except an optional trailing
    `## Build and CI`;
  * the section holds no planning, requirement, review or evidence identifier and no `.planning`;
  * no line of the section without a URL is longer than 125 characters;
  * every `Pinned by `Class`` of the section names a Java test class that exists under src/test or
    src/integrationTest (found by file name);
  * every --require TOKEN occurs in the section.
"""
import os
import re
import sys

PLANNING_ID = re.compile(
    r"\.planning|\bPhase [0-9]+|\b(?:CR|BL|WR|IN)-[0-9]{2}\b|\b[A-Z]{2,6}-[0-9]{2}\b|\b[DLREFT]-[0-9]{1,3}\b")
PINNED = re.compile(r"Pinned by\s+`([A-Za-z0-9_]+)`")
OWN_HEADING = "# 1.7.0_gg9, "
NEXT_HEADING = "\n# 1.7.0_gg8, "
REQUIRED_HEADINGS = ["## Bug Fixes", "## Improvements"]
OPTIONAL_LAST = "## Build and CI"
TEST_ROOTS = ("src/test", "src/integrationTest")


def die(msg):
    print("USAGE ERROR: " + msg)
    sys.exit(2)


def read(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read()
    except OSError as exc:
        die("cannot read %s: %s" % (path, exc))


def test_classes():
    found = set()
    for root in TEST_ROOTS:
        for _, _, names in os.walk(root):
            found.update(n[:-5] for n in names if n.endswith(".java"))
    return found


def cmd_check(args):
    if len(args) < 4 or args[2] != "--heading":
        die("check NEW OLD --heading unreleased|YYYY-MM-DD [--require TOKEN ...]")
    new, old, heading = read(args[0]), read(args[1]), args[3]
    required = []
    if len(args) > 4:
        if args[4] != "--require":
            die("unexpected argument %r" % args[4])
        required = args[5:]
    if heading == "unreleased":
        want = OWN_HEADING + "Unreleased"
    elif re.fullmatch(r"\d{4}-\d{2}-\d{2}", heading):
        want = OWN_HEADING + heading
    else:
        die("--heading is `unreleased` or a date YYYY-MM-DD")
    problems = []
    if new.split("\n", 1)[0] != want:
        problems.append("line 1 is not %r" % want)
    if not new.endswith("\n" + old):
        problems.append("the file does not end with the published v1.7.0_gg8 copy byte for byte")
    cut = new.find(NEXT_HEADING)
    section = new[:cut] if cut >= 0 else new
    if cut < 0:
        problems.append("the v1.7.0_gg8 heading was not found")
    lines = section.split("\n")
    headings = [ln for ln in lines if ln.startswith("## ")]
    if headings[:2] != REQUIRED_HEADINGS or headings[2:] not in ([], [OPTIONAL_LAST]):
        problems.append("headings %s differ from %s (+ optional %s)" % (headings, REQUIRED_HEADINGS, OPTIONAL_LAST))
    for number, line in enumerate(lines, start=1):
        if PLANNING_ID.search(line):
            problems.append("identifier on section line %d" % number)
        if len(line) > 125 and "http" not in line:
            problems.append("section line %d is %d columns" % (number, len(line)))
    classes = test_classes()
    pinned = PINNED.findall(section)
    if not pinned:
        problems.append("no `Pinned by` sentence in the section")
    for name in pinned:
        if name not in classes:
            problems.append("`Pinned by %s`: no such test class" % name)
    for token in required:
        if token not in section:
            problems.append("the section lacks %r" % token)
    for problem in problems:
        print("FAIL changelog: " + problem)
    print("%s changelog: heading=%r pinned=%s" % ("OK" if not problems else "FAIL", want, ",".join(pinned)))
    return 0 if not problems else 1


COMMANDS = {"check": cmd_check}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in COMMANDS:
        die("subcommand is one of " + ", ".join(sorted(COMMANDS)))
    sys.exit(COMMANDS[sys.argv[1]](sys.argv[2:]))

#!/usr/bin/env python3
"""
Proof that the breaking tests actually break.

Run:  python tests/test_mutations.py

A test that has never failed is not a test. This takes index.html, damages
it in one specific way at a time, and checks that test_bank.py notices --
and notices for the RIGHT reason, not by accident.

Each mutation below corresponds to a real way a future edit could quietly
violate a design rule from CLAUDE.md or docs/game-selection.md.
"""

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "index.html"
SUITE = ROOT / "tests" / "test_bank.py"

# (name, find, replace, the phrase the failure message must contain, how many
# occurrences to replace -- -1 means all of them)
MUTATIONS = [
    (
        "a hard word sneaks into child-facing text",
        '"something blue"',
        '"something extraordinarily blue"',
        "too hard for a young reader",
    ),
    (
        "an explain line grows past what you can say out loud",
        'explain:"I read you two things. You pick one — and then you have to say why."',
        'explain:"' + ("I read you two things and then you pick one of them and then "
                       "you tell me the reason why you picked it and we talk about it. ") * 3 + '"',
        "too long to say out loud",
    ),
    (
        "a tier is emptied, so escalation silently stops",
        'easy:["cat","dog","sun","bee","tree","hat","car","bed"]',
        'easy:["cat"]',
        "needs at least 3",
    ),
    (
        "a game points at a renderer that does not exist",
        "play: playPattern",
        "play: playTypoRenderer",
        "is not defined",
    ),
    (
        "two games end up with the same id",
        'id:"count-it"',
        'id:"first-letter"',
        "duplicate game id",
    ),
    (
        "a game gets a tag that is not learning or fun",
        'tag:"learning"',
        'tag:"educational"',
        "must be learning or fun",
    ),
    (
        "someone adds browser storage, and the score becomes a streak",
        "const state = {",
        "localStorage.getItem('x');\nconst state = {",
        "becomes a streak",
    ),
    (
        "someone adds a network call to a product that must work offline",
        "function tick(){",
        "function tick(){ if(false) fetch('/api');",
        "talks to no server",
    ),
    (
        "every game needs the same time, so the length question stops mattering",
        "needsMinutes:", "needsMinutes:0*0+", "the length question changes nothing", -1,
    ),
    (
        "games get so long that the quiet 5-minute shelf empties out",
        "needsMinutes:3",
        "needsMinutes:35",
        "reads as an empty shelf",
        -1,
    ),
    (
        "every game becomes quiet, so the noise question stops mattering",
        "const NOISE = { quiet:0, normal:1, loud:2 }",
        "const NOISE = { quiet:0, normal:0, loud:0 }",
        "the noise question changes nothing",
    ),
]


def run_suite(path):
    result = subprocess.run(
        [sys.executable, str(SUITE), str(path)],
        capture_output=True, text=True,
    )
    return result.returncode, result.stdout + result.stderr


def main():
    src = APP.read_text(encoding="utf-8")

    code, out = run_suite(APP)
    if code != 0:
        print("The unmutated app already fails its own tests. Fix that first.\n")
        print(out)
        return 1

    passed = 0
    problems = []

    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "index.html"

        for mutation in MUTATIONS:
            name, find, replace, expect = mutation[:4]
            count = mutation[4] if len(mutation) > 4 else 1
            if find not in src:
                problems.append("%s -- the text to mutate is no longer in index.html; "
                                "this mutation needs updating" % name)
                continue

            target.write_text(src.replace(find, replace, count), encoding="utf-8")
            code, out = run_suite(target)

            if code == 0:
                problems.append("%s -- SLIPPED THROUGH: the suite still passed" % name)
            elif expect not in out:
                problems.append("%s -- caught, but for the wrong reason "
                                "(expected a message containing %r)" % (name, expect))
            else:
                passed += 1
                print("  caught: %s" % name)

    print("\n%d of %d mutations caught" % (passed, len(MUTATIONS)))

    if problems:
        print("\n%d PROBLEMS:\n" % len(problems))
        for p in problems:
            print("  x %s" % p)
        return 1

    print("the breaking tests break")
    return 0


if __name__ == "__main__":
    sys.exit(main())

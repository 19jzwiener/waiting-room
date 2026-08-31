#!/usr/bin/env python3
"""
Breaking tests for The Waiting Room.

Run:  python tests/test_bank.py

These are guards, not unit tests. Each one encodes a rule from CLAUDE.md or
docs/game-selection.md that is easy to break by accident and expensive to
notice late. If a test here fails, a design rule was violated -- not just
a bug introduced.

Deliberately stdlib-only and dependency-free: this repo has no build step
and is not going to grow one (build law 2).
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Optional path argument so the suite can be run against a mutated copy --
# see tests/test_mutations.py, which proves these checks actually fire.
APP = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "index.html"

# Words of 10+ letters that a 4-8 year old genuinely knows. Anything else
# that long in child-facing text is a rewrite, not an exception.
# See docs/game-selection.md section 9 -- the language rule.
LONG_WORD_ALLOWLIST = {
    "marshmallows", "trampoline", "strawberry", "underwater",
    "skateboard", "remembered", "everything", "everybody",
}

# The explain line is read out loud to a bored child. Minecraft Earth died
# of setup cost; ~15 seconds of speech is roughly 240 characters.
MAX_EXPLAIN_CHARS = 260

REQUIRED_FIELDS = [
    "id", "title", "icon", "tag", "blurb", "keywords",
    "noise", "needsMinutes", "explain", "play",
]

failures = []
checks_run = 0


def check(condition, message):
    """Record a pass or a failure. Never raises -- we want the full picture."""
    global checks_run
    checks_run += 1
    if not condition:
        failures.append(message)


# ---------------------------------------------------------------- parsing


def slice_balanced(text, start, opener, closer):
    """Return the substring from `start` through the matching close bracket.

    Walks character by character tracking depth, and skips over anything
    inside a string literal so a brace in a game's text can't fool it.
    """
    depth = 0
    i = start
    quote = None
    while i < len(text):
        c = text[i]
        if quote:
            if c == "\\":
                i += 2
                continue
            if c == quote:
                quote = None
        elif c in "\"'`":
            quote = c
        elif c == opener:
            depth += 1
        elif c == closer:
            depth -= 1
            if depth == 0:
                return text[start:i + 1]
        i += 1
    raise ValueError("unbalanced brackets starting at %d" % start)


def split_top_level(body):
    """Split the inside of an array on commas that are not nested or quoted."""
    parts, depth, quote, cur = [], 0, None, []
    for i, c in enumerate(body):
        if quote:
            cur.append(c)
            if c == "\\":
                continue
            if c == quote:
                quote = None
            continue
        if c in "\"'`":
            quote = c
        elif c in "[{(":
            depth += 1
        elif c in "]})":
            depth -= 1
        elif c == "," and depth == 0:
            parts.append("".join(cur))
            cur = []
            continue
        cur.append(c)
    if "".join(cur).strip():
        parts.append("".join(cur))
    return [p for p in parts if p.strip()]


def strings_in(text):
    """Every double-quoted literal in a chunk of source."""
    return re.findall(r'"((?:[^"\\]|\\.)*)"', text)


def load_games(src):
    start = src.index("const GAMES = [")
    array = slice_balanced(src, src.index("[", start), "[", "]")
    blocks = split_top_level(array[1:-1])

    games = []
    for block in blocks:
        game = {"_src": block}
        for field in REQUIRED_FIELDS:
            m = re.search(r'\b%s\s*:\s*("(?:[^"\\]|\\.)*"|[A-Za-z0-9_.]+)' % field, block)
            if m:
                val = m.group(1)
                game[field] = val[1:-1] if val.startswith('"') else val

        tiers = {}
        im = re.search(r"\bitems\s*:\s*\{", block)
        if im:
            items_src = slice_balanced(block, block.index("{", im.start()), "{", "}")
            for tier in ("easy", "medium", "hard"):
                tm = re.search(r"\b%s\s*:\s*\[" % tier, items_src)
                if tm:
                    arr = slice_balanced(items_src, items_src.index("[", tm.start()), "[", "]")
                    tiers[tier] = split_top_level(arr[1:-1])
        game["items"] = tiers
        games.append(game)
    return games


# ---------------------------------------------------------------- the tests


def test_structure(games):
    check(len(games) > 0, "no games parsed out of index.html at all")

    seen = set()
    for g in games:
        gid = g.get("id", "<no id>")
        for field in REQUIRED_FIELDS:
            check(field in g, "game %s is missing the field %r" % (gid, field))
        check(gid not in seen, "duplicate game id %r" % gid)
        seen.add(gid)

        check(g.get("tag") in ("learning", "fun"),
              "game %s has tag %r; must be learning or fun" % (gid, g.get("tag")))
        check(g.get("noise") in ("NOISE.quiet", "NOISE.normal", "NOISE.loud"),
              "game %s has noise %r; must be a NOISE constant" % (gid, g.get("noise")))
        check(re.fullmatch(r"\d+", g.get("needsMinutes", "")) is not None,
              "game %s has a non-numeric needsMinutes %r" % (gid, g.get("needsMinutes")))


def test_tiers(games):
    """Escalation only works if every tier has something in it."""
    for g in games:
        gid = g.get("id")
        for tier in ("easy", "medium", "hard"):
            items = g["items"].get(tier)
            check(items is not None, "game %s has no %s tier" % (gid, tier))
            check(items and len(items) >= 3,
                  "game %s tier %s has %d items; needs at least 3 or it repeats immediately"
                  % (gid, tier, len(items or [])))


def test_renderers(games, src):
    """Every game points at a renderer that exists, and none rot unused."""
    defined = set(re.findall(r"^function (play\w+)", src, re.M))
    used = {g.get("play") for g in games}

    for g in games:
        check(g.get("play") in defined,
              "game %s points at renderer %r which is not defined" % (g.get("id"), g.get("play")))
    for fn in sorted(defined - used):
        check(False, "renderer %s is defined but no game uses it -- dead code" % fn)


def test_language_rule(games):
    """docs/game-selection.md section 9. The easiest rule to break silently."""
    for g in games:
        gid = g.get("id")
        texts = [g.get("explain", ""), g.get("blurb", "")]
        for tier_items in g["items"].values():
            for item in tier_items:
                texts.extend(strings_in(item))

        for text in texts:
            for word in re.split(r"[^A-Za-z']+", text):
                if len(word) >= 10 and word.lower() not in LONG_WORD_ALLOWLIST:
                    check(False,
                          "game %s uses the word %r (%d letters) in child-facing text; "
                          "too hard for a young reader" % (gid, word, len(word)))


def test_explain_is_short(games):
    """It gets read out loud to a bored child. Setup cost is a killer."""
    for g in games:
        explain = g.get("explain", "")
        check(len(explain) <= MAX_EXPLAIN_CHARS,
              "game %s has a %d-character explain line; over %d is too long to say out loud"
              % (g.get("id"), len(explain), MAX_EXPLAIN_CHARS))


def test_offline_forever(src):
    """The architecture that makes this product cheap. Guard it in a test.

    No servers, no network, no accounts, and nothing that survives the
    session -- persistence is how a score quietly becomes a streak.
    """
    banned = {
        "localStorage": "browser storage -- a saved score becomes a streak (dossier 3a)",
        "sessionStorage": "browser storage -- session state belongs in the state object",
        "indexedDB": "browser storage",
        "fetch(": "network call -- this app does no inference and talks to no server",
        "XMLHttpRequest": "network call",
        "WebSocket": "network call",
        "navigator.geolocation": "GPS killed every product in the graveyard (dossier 3b)",
    }
    for needle, why in banned.items():
        check(needle not in src, "index.html contains %r: %s" % (needle, why))

    for url in re.findall(r'(?:src|href)\s*=\s*"(https?:)?//[^"]*"', src):
        check(False, "index.html loads an external resource; it must work on airplane mode")


def test_no_cross_session_score(src):
    """Within-session refereeing is fine. Anything that persists is not."""
    check("score:{ adult:0, kid:0 }" in src or "score: { adult: 0, kid: 0 }" in src,
          "the scoreboard should start at zero inside the session state object")


def test_coverage(games, src):
    """Both opening questions must actually change what the parent sees,
    and the tightest filter must still show a real shelf of games."""
    # Read the real values out of index.html rather than assuming them. If
    # someone flattens the NOISE constants, this test has to notice.
    decl = re.search(r"const NOISE = \{([^}]*)\}", src).group(1)
    noise_rank = {"NOISE." + k: int(v) for k, v in re.findall(r"(\w+)\s*:\s*(\d+)", decl)}
    check(len(set(noise_rank.values())) == 3,
          "the three NOISE levels are not distinct, so the noise question changes nothing")

    def fits(minutes, noise):
        return [g for g in games
                if noise_rank[g["noise"]] <= noise and int(g["needsMinutes"]) <= minutes]

    tightest = fits(5, 0)
    loosest = fits(40, 2)

    check(len(tightest) >= 6,
          "only %d games at 5 minutes and quiet; a library that small reads as an empty shelf"
          % len(tightest))
    check(len(loosest) == len(games),
          "40 minutes and loud shows %d of %d games; the loosest filter should show everything"
          % (len(loosest), len(games)))

    # Each opening question is tested on its OWN axis. Comparing the tightest
    # filter against the loosest lets either question hide the other doing
    # nothing -- which is exactly the bug this check exists to find.
    check(len(fits(40, 0)) < len(fits(40, 2)),
          "the noise question changes nothing at 40 minutes; one of the two inputs is decoration")
    check(len(fits(5, 2)) < len(fits(40, 2)),
          "the length question changes nothing when loud; one of the two inputs is decoration")


# ---------------------------------------------------------------- runner


def main():
    if not APP.exists():
        print("FAIL  index.html not found at %s" % APP)
        return 1

    src = APP.read_text(encoding="utf-8")
    games = load_games(src)

    test_structure(games)
    test_tiers(games)
    test_renderers(games, src)
    test_language_rule(games)
    test_explain_is_short(games)
    test_offline_forever(src)
    test_no_cross_session_score(src)
    test_coverage(games, src)

    total_items = sum(len(v) for g in games for v in g["items"].values())
    print("The Waiting Room -- %d games, %d items, %d checks" % (len(games), total_items, checks_run))

    if failures:
        print("\n%d FAILED:\n" % len(failures))
        for f in failures:
            print("  x %s" % f)
        return 1

    print("all passing")
    return 0


if __name__ == "__main__":
    sys.exit(main())

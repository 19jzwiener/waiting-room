# The Waiting Room

**A game for a parent and a young child to play *together* while they're stuck waiting.** Pediatrician's office. DMV. Delayed flight. A 40-minute car ride.

It's one HTML file. No build step, no framework, no npm, no server, no network calls, no storage. **Download it, double-click it, and it works on airplane mode** — which matters, because a basement clinic with no signal is exactly where you'd want it.

---

## Try it in about five seconds

```
git clone https://github.com/<you>/waiting-room.git
cd waiting-room
```

Then **double-click `index.html`**. That's the whole install.

To try it on your actual phone, serve the folder and open the address on your phone's browser:

```
python -m http.server 8000     # then http://<your-computer's-ip>:8000
```

`preview.html` shows the app in eight phone frames at once, which is how I check layout without juggling devices.

---

## How it works

The parent answers **two questions** — *how long are you stuck?* and *can you make noise?* — and those two answers are the entire input. A quiet clinic and a car are genuinely different games.

The app then hands back a game the **two of you play together**, with the phone acting as referee and scorekeeper. It ends when the wait does.

**The phone is not the entertainment.** It holds a secret, keeps time, settles arguments, and remembers whose turn it is. No round has the child staring at the screen as the activity. That constraint is the whole design, and it's what `docs/game-selection.md` spends 25KB defending.

There are **19 games and 387 prompts** in the bank right now, across five screen roles. Difficulty has three tiers, and the parent can nudge it *younger* or *older* mid-game — never "easier" or "harder", because a kid who can read the screen shouldn't be told they failed.

---

## Status: built, and completely untested on real humans

**This is early. It runs end-to-end and it's fun to poke at, but no real parent and no real child have ever played it.** Zero playtests. I don't have kids of my own, so the first honest test is waiting on my young cousins visiting.

Everything in `research/` is desk research from August 2026 — including the market claims that make the case for it (that ~95% of apps for under-5s carry ads, and that ad complaints are ~35% of 1-star reviews in the kids category). Those came from AI research agents and **I have not re-verified them at source.** The repo marks verified claims `[V]` and reasoning `[R]` precisely so that distinction doesn't quietly disappear. Don't quote them as fact, including back at me.

So: a fun thing to build, and a real thing to test whenever I get the chance.

---

## The rules it's built under

Three build laws, written down before any code, on the principle that a build dies of complexity long before it dies of a bad idea:

1. **Shippable beats better.** The first question about any change is *can this be finished and shown as made?* — not *is this the best version?*
2. **Simple and organized is a constraint, not a preference.** Every added system, layer, or abstraction has to justify itself. When in doubt, don't add it.
3. **Showable.** There must always be a version you can hand someone.

Those laws are why there's no build step and why the game bank is a plain array in the file. And one product rule that isn't up for revisiting: **no ads, ever.** Not "later, tastefully." That position is the entire point.

---

## The tests are design guards, not unit tests

```
python tests/test_bank.py       # 452 checks on the design rules
python tests/test_mutations.py  # proves those checks actually fail when broken
```

Each check encodes a rule that's easy to break by accident and expensive to notice late: that every word a child reads stays readable to a child, that nothing reaches the network or browser storage, that both opening questions still change what you get. **If one fails, a design rule was violated — not just a bug introduced.**

The second file is the one I like: it deliberately breaks the app eleven ways (sneaks a hard word into child-facing text, empties a difficulty tier, makes every game quiet so the noise question stops mattering) and fails if the guards *don't* catch it. Tests that are never tested aren't guards.

---

## Layout

| Path | What's in it |
|---|---|
| `index.html` | **The app.** All of it. |
| `preview.html` | The app in 8 phone frames, for checking layout. |
| `docs/game-selection.md` | The design record — which games get in, what the phone may and may not do, and every decision I've reversed. |
| `docs/open-questions.md` | What's still undecided, and what's blocking. |
| `tests/` | The design guards. |
| `research/` | What's known, with sources and honesty labels. |
| `CLAUDE.md` | Full working context, for me and for Claude Code. |

If you only open one supporting file, make it `docs/game-selection.md` §2–§3 — that's where the actual thinking is.

# CLAUDE.md — The Waiting Room

> **Read this first.** Full context for working in this repo in any conversation.

---

## What this is

**A paid, ad-free, fully offline app that gives a parent and a young child a game to play *together* while they are stuck waiting.**

Pediatrician's office. DMV. Delayed flight. A 40-minute car ride. The app opens at the exact second the child says *"I'm bored."*

**The loop, in one breath:** the parent says how long they're stuck and whether they can be loud → the app hands them a game the two of them **play together**, with the phone as referee and scorekeeper → it ends when the wait does.

**Not** a screen the kid stares at alone. The phone is the referee, not the babysitter.

---

## 🔒 THE THREE BUILD LAWS — read before every session

Set 2026-08-31, at the moment this repo was created. **They outrank every research finding in `research/`.**

⚖️ **The reason, in one line:** *complexity is what stops a build — so this one stays simple and organized enough to be shown as made.*

| # | Law | What it means here |
|---|---|---|
| **1** | 🥇 **SHIPPABLE BEATS BETTER** | The first question about any change is *"can this be finished and shown as made?"* — not *"is this the best version?"* A finished small thing beats an unfinished good one. |
| **2** | 🧹 **SIMPLE AND ORGANIZED IS A CONSTRAINT, NOT A PREFERENCE** | This app can be re-grown into something too complex to finish. Every added system, layer, or abstraction must justify itself against law 1. When in doubt, don't add it. |
| **3** | 👀 **SHOWABLE** | There must always be a version you can hand someone and say *"I made this."* If the repo goes a stretch with nothing runnable, that is the warning sign. |

**A build dies of complexity long before it dies of a bad idea.** That is the failure this repo exists to not repeat.

---

## 🛑 The four "how not to die" laws (from the research)

Four independent research lanes reached these separately. The Waiting Room was picked partly *because it obeys all four by construction* — keep it that way.

1. **No GPS, no servers, no content treadmill.** The location-game graveyard is uniform: Wizards Unite, Minecraft Earth, Peridot, Marvel Move, Randonautica, Zombies Run. Every one died of server cost, a content treadmill, or GPS dependency.
2. **If someone would rather just ask ChatGPT, it dies.** AI wrappers churn ~65% in 90 days.
3. **Never win on generated prompts — win on sequencing and memory.** Be the dealer, not the deck.
4. **Organise and present; never interpret.**

⭐ **And the reframe that decides the whole design: it is INSTRUMENT vs SCOREKEEPER, not gamified vs not.** Merlin Bird ID doesn't gamify birds — it makes birds *legible*. 12M users in 2024, no points, no streaks, no leaderboard. Pokémon Sleep gamified sleep and its search interest halved. **Do not staple points onto this.**

---

## The architectural decision that makes it cheap

**Pre-generate a large offline bank of games with AI, once. The shipped app does no inference.**

Consequences, all of them good:
- **No servers.** No API bill. No scaling problem. No uptime.
- **Works on airplane mode**, in a basement clinic with no signal — which is exactly where the user is.
- **No content treadmill** — the bank is regenerated when *you* choose, not on a schedule the users set.
- The build stays inside law 1.

**The generation pipeline is a build-time tool, not a product feature.** Keep it that way.

---

## The moat, and it is not technical

- Ad complaints are **~35% of all 1-star reviews in the kids category — the highest ad-complaint ratio of any app category.**
- **95% of apps for children aged 5 and under carry advertising.**
- Therefore: **"paid, zero ads, fully offline" is an unclaimed position.**

That is a positioning moat, not a tech one — and that is fine. It is the kind a solo builder can actually hold, because holding it costs nothing but refusing money.

🛑 **The single decision that would kill this product: adding ads.** Not "later, tastefully." Ever.

---

## Who it's for

**The parent.** They pay, they open it, they play it. The child is the co-player, not the customer.

Ages roughly **4–8** for the child. Wait lengths **5 to 40 minutes**.

Two constraints the parent gives at open, and they are the whole input:
1. **How long are you stuck?**
2. **Can you make noise?** (a quiet clinic and a car are different games)

---

## Repo layout

```
waiting-room/
├── CLAUDE.md            # THIS FILE
├── README.md            # short human-facing description
├── index.html           # 🎮 THE APP. The whole thing. Double-click it.
├── preview.html         # the app in 8 real phone frames, for checking layout
├── tests/               # Python guards on the design rules (see below)
├── research/            # what we know and where it came from (see research/_index.md)
└── docs/                # decisions + open questions
```

**There is no build step, no npm, no framework, and there is not going to be one.** `index.html` opens by double-clicking and works on airplane mode. That is the Q1 answer (`docs/open-questions.md`), and the plain-HTML choice is scoped to the front end only — anything server- or tooling-side stays Python.

### Running it

```
python -m http.server 8000     # then open http://<your-ip>:8000 on a phone
python tests/test_bank.py      # 452 checks on the design rules
python tests/test_mutations.py # proves those checks actually fail when broken
```

The tests are **guards, not unit tests.** Each one encodes a rule from this file or from `docs/game-selection.md` that is easy to break by accident and expensive to notice late — the language rule, the no-network/no-storage architecture, whether both opening questions still change anything. **If one fails, a design rule was violated, not just a bug introduced.** Run them after touching `index.html`.

### Where the thinking lives

`docs/game-selection.md` is the design record: which games get in, the filters they must pass, what the phone is and is not allowed to do, and every decision reversed since. **Read §2, §3, §13 and §14 before changing a game.**

⭐ **§14a is the one that decides things now, and it supersedes §13a's table:** a game where **the parent cannot lose** has nothing at stake, so the only thing that can change between rounds is the word on the card. "Too basic for a six-year-old" is not a content problem, and no number of items will fix it. §14b is the corollary: **repair beats adding.** A new game has to bring a *mechanism* the bank lacks, not content it lacks.

---

## 🔴 What is NOT known

**Nobody has been asked.** Zero conversations with a real parent. Every claim in `research/` is desk research from 2026-08-29.

The research's own verdict on what comes next: *"fifteen conversations, not more searching."* **More research agents will not help.** The evidence ceiling for desk work was reached before this repo existed.

**Do not build a pitch on any research number without re-verifying it at source.** The sources are all linked in `research/`.

---

## Known real risks

| Risk | Status |
|---|---|
| Nobody has validated the pain with a real parent | **Open.** The next instrument is a human, not an agent. |
| Kids-category App Store rules + COPPA (children's privacy law) | **Open.** Paid + offline + no ads is the *easy* side of it, but it is real and unresearched. |
| "Paid app for parents" is a hard sell against free | **Open.** The no-ads pitch is the whole answer, and it is untested. |
| Play-together games need the parent to actually participate | **Open.** A tired parent in a waiting room may want the easy thing, which is a screen for the kid. This is the thesis risk. |

---

## Where this came from

Picked 2026-08-31, on the strength of the research in `research/` — and because it obeys all four "how not to die" laws above by construction.

---

## Working in this repo

- **Challenge complexity.** If a change is drifting toward a new system, layer, or abstraction, say so — that is the whole point of law 2.
- **One thing at a time.** The design record in `docs/game-selection.md` §13 exists because changes here get reversed when they arrive in batches.
- **Run the guards after touching `index.html`.** They encode the rules in this file.

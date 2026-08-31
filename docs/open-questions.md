# Open Questions

> Things that genuinely need a decision. **Not** a backlog — if an item here is answered, replace it with the answer and say when.
>
> 🛑 **Ordering rule:** an answer that unblocks a *shippable* thing outranks an answer that makes the product *better*. Build law 1.

---

## 🔴 Blocking — answer before building

*(Q1 was here. Answered 2026-08-31 — see Answered.)*

### Q2 · One-time purchase, or subscription?

**The research leans one-time.** Health-app day-30 retention runs 3–10%, most lose >90% of users in three months, and the lane noted **The Walk survives precisely because it is a one-time purchase.**

**[R] The shape argument:** this gets used when someone is stuck — a handful of times a month, forever. A subscription makes a promise of continuous value that this product does not make. A one-time purchase matches what it actually is.

**Against:** one-time purchase means no recurring revenue and a harder second act.

**Not answered.** Leaning one-time on the evidence.

---

## 🟡 Shapes the build — answer early, but not blocking

### Q3 · Is a 40-minute wait one long game, or a sequence of short ones?

A 5-minute game and a 40-minute game are probably **not the same game scaled.** This shapes how the offline bank is structured, so it wants an answer before the bank format is fixed.

**[R] Leaning: a sequence.** Kids that age don't hold one thread for 40 minutes, and a sequence degrades gracefully when the wait ends early — which it always does.

**Answered in practice 2026-08-31, though not yet validated.** The app is built as a sequence: a library of short games, every round a valid stopping point, no arc. The review confirmed the reasoning independently — a game with a build-up and a payoff is a game this app's own purpose ruins, because the nurse calls your name at minute twelve. The remaining question is only whether a 40-minute wait *feels* like one thing, and the current answer is pacing and a session receipt at the end, not a plot.

---

### Q4 · How does the bank avoid feeling same-y by week three?

This is graveyard killer **(c) — novelty with no second act**, the one risk the offline architecture does *not* solve. Randonautica died of it with 10.8M users.

**[R] Candidate answers, unresearched:** a big enough bank that repeats are rare · games that vary with what's physically in the room · variants of a known game rather than always-new games. **Pick one deliberately; don't hope.**

**Progress 2026-08-31 — the answer is leaning hard toward "the room".** Three games now take their content from the room the players are actually sitting in rather than from the bank (It's In This Room, Count It, First Letter Hunt). That content is infinite, perfectly tailored, and costs nothing to generate. See `game-selection.md` §12.

**The strongest unbuilt answer is cross-session memory of what has already been dealt** — the dossier calls sequencing and memory the moat outright. It was deliberately not built because it would be the first persistence in the app, and persistence is where complexity tends to take hold. **It gets its own session, with a "forget everything" control, and it touches Q5.**

---

## ⚪ Later

### Q5 · Kids-category App Store rules and COPPA
Unresearched. Paid + offline + zero ads + no accounts is the easy side of children's-privacy law, but "easy side" is not "checked." **Do not ship without checking.**

### Q6 · What is the child's age range, exactly? — **largely dissolved 2026-08-31**

The research says 4–8, which is a wide developmental span. The four-lane review found the answer without splitting the bank: **the difficulty tiers were already an age proxy rather than a mastery ladder.** Odd One Out easy is `apple / banana / chair`; hard is `whisper / shout / listen`. Those are a four-year-old's game and an eight-year-old's game.

So the app ships a **younger / older** control on every play screen instead of an age question at the door. The parent knows their child better than an age field would — including that the same child is a different player at 5pm.

**What is still open:** whether three tiers is enough resolution across a four-year span. That needs a real child, not more reasoning.

---

## Answered

### Q1 · What is it built in, and where does it run? — **answered 2026-08-31**

**The call: one HTML file. Plain HTML/CSS/JS, no framework, no build step, no npm.** It opens on a phone from the home screen. That is the front end for the first showable version.

**The exception this carves out is deliberately tiny.** It is an exception for a *document*, not for an architecture — no toolchain to maintain, nothing to install, nothing that can rot. An exception the size of a React + TypeScript front end would not have been worth it.

**Why this and not the other two options:**

- **Native (Expo / React Native)** was rejected for now. Store billing would make "paid, no ads" trivial and the store is the category's real home — that is a genuine cost of this decision. But it brings a full JS toolchain, an Apple developer account, and a build pipeline — exactly the shape of complexity that stops a build before it ships. Build law 1.
- **A properly-built PWA** was rejected *for now*, not forever. Service worker and offline install are the right end state; they are not the right first move, because there is nothing to install yet.

**What this decision does NOT decide:** native vs PWA for the shipped product. That stays genuinely open, and it stays cheap to answer later **because the game bank is JSON and ports anywhere.** The bank is the asset; the front end is a viewer.

**And Python still owns the part that matters:** the generation pipeline and the test guards are Python, and that is where the interesting work happens.

---

### Q1 was also demoted from blocking, same date.

It was listed 🔴 blocking. It was not. Zero games exist, so "PWA vs native" was a decision about a product with no content and no proven format — deciding the architecture before knowing what is being built, which is the failure mode this repo exists to avoid.

**The order that replaces it:**

1. **5 games written by hand**, played with a real kid. Proves what a game record actually needs to contain.
2. **The one HTML file** — two questions (how long / can you be loud), deals one of those 5. Showable. Build law 3.
3. **The Python generator** — now aimed at a schema proven by hand, not invented from nothing.
4. **Then** revisit native vs PWA, holding something real.

Generating a bank before step 1 produces a large number of bad games in the wrong format.

---

## 🔜 If you are picking this up fresh

The app exists and runs. `python tests/test_bank.py` should say **all passing**.

**The three things the four-lane review found and left undone** (`docs/game-selection.md` §13g), in the order they are worth doing:

1. **The primary button changes position every round**, because it sits under a card whose height varies from one letter to three lines — so the parent has to look at the screen to find "Next", which is the exact thing §7 says to test for. The fix is a bar pinned outside the scroll area. Largest remaining structural change.
2. **Search probably does not earn its place at 15 games** — it costs ~150px above the fold at 320px and requires knowing what you are looking for. Two toggle chips (Learning / Fun) would do the real job in one thumb tap, and would delete the `keywords` field entirely.
3. **Word Chain needs the spelling of a word you only heard**, which a four-year-old cannot do. Clearest cut candidate in the bank.

**And the thing that is not a code change:** nobody has played any of this with a child. Every design call in this repo is reasoning, not evidence.

# How we decide on games

> **Written 2026-08-31**, before a single game had been played with a real child.
> Everything below the framework is **[R]** — reasoning, not findings. The five games are *instruments*, not a shortlist.

---

## 🎯 The job of the first five games

**Not to be good. To break the schema.**

Nobody knows what a game record needs to contain, so five games get written by hand and played with a real kid. The fields they demand *become* the bank format. Invent the format first and the Python generator gets aimed at a schema that came from nowhere.

Their second job is to test **risk #1 in the dossier** — a tired parent may want the easy thing, which is a screen for the kid.

---

## 1 · Don't invent games

The instinct is to design five original games. That is the wrong move, and the research already says so — **law 3: "Never win on generated prompts — win on sequencing and memory. Be the dealer, not the deck."**

If the value is in the dealing, the deck should be cards that already work: I Spy, 20 Questions, Would You Rather, categories, story relay, the alphabet game. A century of car rides has playtested these on millions of children. They are free, proven, and unownable — which is fine, because **nobody buys this app for the games.** They buy it for knowing *which* game to deal to a 5-year-old with 12 minutes left in a quiet room, and for remembering what was already played.

**The practical reason matters more than the philosophical one:** if the games are invented, then at the table two things are under test at once — is this game fun, *and* does the app's format work. When it flops, there is no way to tell which failed. Start from known-fun games and the app is the only variable.

---

## 2 · The filters — what disqualifies a game

| Filter | Where it comes from |
|---|---|
| **The phone holds; it does not perform.** | See §3 — this one has its own section |
| **No props beyond the room.** A clinic gives you chairs, people, a window, hands, voices. Not paper, pen, table, or room to move. | The actual setting |
| **Explainable out loud in ~15 seconds.** | Minecraft Earth died of setup cost, and the user has a bored child *right now* |
| **No reading required of the child.** A 4-year-old cannot read. The parent reads aloud, or nobody does. | Q6 — the 4–8 span |
| **No points, no streaks, no badges.** | §3a of the dossier — the overjustification effect |
| **Abandonable mid-round with nothing lost.** | 👇 |

### ⭐ On that last one

**The wait always ends unpredictably.** The nurse calls your name mid-round. **A game with a build-up and a payoff is a game the app's own purpose ruins.**

This kills anything with a scoring arc, and it is an independent argument for **Q3's "sequence of short games"** — which the open questions were already leaning toward. It was not written down anywhere before this doc.

---

## 3 · What the phone is allowed to do

**Decided 2026-08-31 by Joseph, and it is deliberately looser than "phone face-down":**

> **The phone can hold text, hold a secret, hold state, and keep time. It cannot be the entertainment.** No round should have the child staring at the screen as the activity.

A screen with text in a box is fine. Typing a quick sentence is fine. What is out is the screen being *watched* — animation, effects, tapping as the game. That is a cartoon, and **a cartoon is the competitor, not the product.**

### The four roles this gives the screen

| `screen_role` | What it means | Example |
|---|---|---|
| **`secret`** | It knows something one player can see and the other cannot | I Spy where the phone assigns the object — so the kid cannot accuse the parent of changing their mind mid-round |
| **`card`** | Both players read the same prompt | Would You Rather, categories, story seeds |
| **`notepad`** | Someone types something short, hidden until a reveal | Story relay, guess-my-word, a sealed prediction |
| **`referee`** | Timer, whose turn, what has already been played | Already the plan in §4c |

⭐ **`secret` is the strongest of the four, and it is the one thing a printed deck of cards genuinely cannot do.** Worth noticing: in a category where everything else is a century old, that is a small piece of real product advantage.

**Guardrail on `notepad`:** a sentence, not a paragraph. Typing is setup cost.

---

## 4 · How the five get picked — spread, not quality

The five are a **sampling design.** Five similar games agree with each other and teach nothing. Five games in five different corners demand five different fields.

Spread across: **noise** (quiet / normal / loud) · **length** (dies at 5 min / sustains 20+) · **props** (nothing / the room / the body) · **who leads** (parent / kid / alternating / nobody) · **mode** (spotting / deduction / verbal / imagination / physical) · **`screen_role`** (all four).

---

## 5 · The draft five

🛑 **[R] — unplayed. Each one is here because of the corner it occupies, not because it is the best game.**

### 1 · "It's In This Room" — *I Spy, but the phone decides*

- **The 15-second explain:** *"The phone is going to tell me something to find in this room. You have to guess what it is. I can only say hot or cold."*
- **`screen_role`: `secret`** — the phone tells the parent what to spy.
- **Why the phone earns its place:** it removes the parent's thinking *and* it settles the oldest I Spy argument in history — the kid cannot accuse the parent of changing their mind, because the phone has it written down.
- **Corner:** quiet · short (3–4 min, sequences well) · uses the room · parent-led · spotting.

### 2 · "You Know, I Don't" — *20 Questions, with the child in charge*

- **The 15-second explain:** *"You get to look at the phone. Don't show me. I have to figure out what it is, and you can only say yes or no."*
- **`screen_role`: `secret`** — but shown to **the child**, not the parent.
- **Why it is in the five:** it is the only one where the **child holds the power and the parent does the work.** That is a direct probe at risk #1. It will either be the best-loved game here or it will expose that a tired parent will not do it.
- **The pre-reader problem, on purpose:** a 4-year-old cannot read the word. Emoji, a whispered word, or a parent-glance-first are all possible fixes — **which one is needed is a thing the table test should decide, not this doc.**
- **Corner:** quiet · sustains 10–20 min · no props · kid-led · deduction.

### 3 · "Would You Rather" — *the exhausted-parent baseline*

- **The 15-second explain:** *(read the card aloud)*
- **`screen_role`: `card`.**
- **Why it is in the five:** it is the **control.** Near-zero effort from the parent, infinitely interruptible, no rules to hold. **If parents reach for this one every time and skip the other four, that is not a failure of the test — that is the single most valuable finding available**, and it would reshape the whole bank.
- **Corner:** quiet · dies at 5 min · no props · nobody leads · verbal.

### 4 · "The Story We're Both Writing" — *the deliberate rule-breaker*

- **The 15-second explain:** *"One sentence each. I start. No peeking at what I put."*
- **`screen_role`: `notepad`** — alternating typed sentences, read back at the end.
- **Why it is in the five, honestly:** it **breaks the abandonable rule on purpose.** The read-back is a payoff, so being interrupted costs something. It also puts real typing friction in front of a real parent. **Both of those are unknowns worth buying with one of the five slots.**
- **Corner:** normal volume · sustains 15+ min · no props · alternating · imagination.

### 5 · "Copy That" — *the loud one*

- **The 15-second explain:** *"I do a clap pattern, you copy it. Then you make one up and I copy it."*
- **`screen_role`: `secret` → `referee`** — the phone shows the leader a pattern, then counts rounds.
- **Why it is in the five:** it is the only game here that **fails in a clinic and works in a car.** It is what makes the "can you be loud?" question mean something. If noise never actually changes what gets dealt, one of the app's two input questions is decoration.
- **Corner:** loud · short · uses the body · alternating · physical.

### Coverage check

| | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **noise** | quiet | quiet | quiet | normal | **loud** |
| **length** | short | long | short | long | short |
| **props** | room | none | none | none | body |
| **leads** | parent | **kid** | nobody | alternating | alternating |
| **mode** | spotting | deduction | verbal | imagination | physical |
| **`screen_role`** | secret | secret | card | notepad | secret→referee |

Every column of every axis is hit at least once. That is the whole reason these five and not five better ones.

---

## 6 · 🔬 The hypothesis these five are really testing

**[R] — and if it holds, it changes the Python generator completely.**

Look at what each game needs as content:

- **It's In This Room** → a list of *things to spy*
- **You Know, I Don't** → a list of *objects to guess*
- **Would You Rather** → a list of *paired choices*
- **The Story We're Both Writing** → a list of *story seeds*
- **Copy That** → a list of *clap patterns*

**Those are five different shapes. The payload is not uniform.**

If that holds, then **the bank is not a list of 500 games. It is ~10 game types, each with its own content list.** And the generator is not "write 500 games" — it is "write 500 *items* for a type whose rules are already fixed and already known to be fun."

That is a smaller, sharper, far more reliable Python job, and it is much harder to get wrong. **It is also exactly the kind of thing that only becomes visible by writing games by hand first.**

🛑 **Confirm it at the table before building anything on it.**

---

## 7 · What to record at the table

Two questions per game, and only two:

1. **Was the phone watched?** If either of you was looking at the screen as the activity, the format is wrong.
2. **Did the parent enjoy it or endure it?** That is risk #1, and a table test is the only instrument that answers it.

Then one open field: **what did the game need that this doc did not give it?** That field is where the schema actually comes from.

---

## 8 · Added 2026-08-31 — the bank went from 5 games to 15

The first five were a sampling design. Ten more were added once the library screen made the shelf look empty.

**Still no invented games.** Every one is canon — rhyming, word chains, odd-one-out, memory chains, don't-say-yes, statues, higher-or-lower. §1 holds.

**New split:** 7 tagged `learning`, 8 tagged `fun`. The tag shows on the tile and is searchable, so a parent who wants the learning ones can find them — **without the app deciding for them.**

- **Words / letters:** First Letter Hunt · Same Sound (rhyming) · Word Chain
- **Numbers:** Count It · Higher or Lower
- **Thinking / memory:** Odd One Out · I Went to the Shop
- **Fun:** Finish the Sentence · Don't Say Yes · Silly Statues

---

## 9 · 🔤 The language rule — decided 2026-08-31 by Joseph

> **Every word a child sees or hears has to be readable and understandable by a young child.** Short words, plain sentences, nothing abstract.

The strictest case is **You Know, I Don't**, because it is the one game where the **child reads the screen**. Everywhere else the parent reads aloud, which buys a little room — but not much, because a 4-year-old still has to follow it by ear.

Existing items were rewritten against this rule:

| Before | After |
|---|---|
| "something that would be completely useless on the moon" | "something you would not need on the moon" |
| "something that has been touched by more than a hundred strangers" | "something lots of people have touched" |
| "be enormously lucky one day a year" | "be very lucky one day a year" |
| "know how your story ends" | "know what happens tomorrow" |

**How to check it:** scan every child-facing string for words of 10+ letters. The only ones that should survive are words children already know — *marshmallows, trampoline, strawberry, skateboard*. Anything else is a rewrite.

**This is a hard filter on the generator too.** When the Python tool starts writing items, this rule goes in the prompt and in the review pass. It is the easiest rule for a language model to quietly break.

---

## 10 · The filter numbers stopped being the problem

| Wait + noise | Games shown |
|---|---|
| 5 min, quiet | 10 |
| 15 min, quiet | 12 |
| 40 min, loud | 15 |

**273 items across 15 games.** *(Counts updated 2026-08-31 after the four-lane review — see section 13.)* The thin-shelf problem from the first build is gone without touching `needsMinutes` — so that filter stays exactly as it is until a real session says otherwise.

**Note on the noise filter:** a quiet game is allowed at every noise level, so "loud" shows everything and "quiet" narrows. That is intended. Noise only ever *adds* games.

---

## 11 · 📱 `preview.html`

A harness, not a product screen: the app running live in eight real phone frames side by side — 320px up to iPad mini — with a scale control.

**The 320px frame is the one that matters.** If the library grid or a button label breaks anywhere, it breaks there first.

---

## 12 · ⭐ It's In This Room was rebuilt — 2026-08-31, Joseph's call

**The phone no longer picks the thing. You pick it, and the phone holds you to it.**

### The question that caused it

> *"Why are we telling them what to look for, and not having them find something and write it down in a little box?"*

### Why the new version is right

The old design answered **"what should I look for?"** — a question nobody actually has. You are in a room; there is stuff everywhere.

The new design answers **"did you change your mind?"** — which is the real, recurring way I Spy falls apart with a small child. The parent forgets, or half-changes the answer when the kid gets close, and the kid can always tell. **The phone becomes an honest witness.**

That is a strictly better use of the screen than being a prompt dispenser, and it is a thing a printed card deck cannot do — so it strengthens the same point §3 made about `secret`.

### The second reason, which matters for the whole bank

**The room is free content: infinite, perfectly tailored, and costing nothing to generate.**

The old version had to be generic — *"something blue"* — precisely **because the phone does not know what is in a clinic in Ohio.** The new version needs no bank at all.

🔬 **Worth watching for:** this is the first game whose content is *the room* rather than the bank. If more games can be built that way, they are the cheapest games in the product and the most immune to feeling same-y in week three — which is graveyard killer (c), the one risk the offline architecture does not otherwise solve.

### What survived

The old item list is still there, demoted to a **"can't think of one"** nudge. It shows a *category* to look for — never the answer. The tired parent keeps an escape hatch; the phone still never picks.

**`screen_role` is now `notepad` → `secret`.** First a box to type into, then a locked panel reading *"Locked in. No changing your mind."* that can be tapped to check.

### Note on Higher or Lower

That game still has the phone pick the number, and should — there is no room to look at, and a parent picking their own number is exactly where the cheating creeps back in.

**Updated 2026-08-31:** who *holds* the number now alternates between the two players, so the parent is a guesser half the time rather than a permanent referee. See section 13d.


---

## 13 · The four-lane review — 2026-08-31

Four agents reviewed the app in parallel against the build laws: the shell, all fifteen games, the game-type rules, and interactivity/personalisation. What follows is what **two or more of them found independently**, which is the only part worth trusting.

### 13a · ⭐ The finding that mattered most

> **A rule the phone does not hold is a rule that does not exist.**

Six of the nine card games had a *"and then we swap"* rule living only in the spoken `explain` string. A tired parent in a clinic does not run a rules engine in their head — that is what they bought the phone for. So the swap never happened, the parent stayed the reader and the judge, and the game quietly became a quiz.

**Three lanes reached this from different directions**, and it is the single biggest lever on risk #1 (a tired parent wanting the easy thing). **Refereeing turn order is the cheapest thing the phone can do.**

The correlation found by the game lane is exact:

| Phone HOLDS something | Phone only SHOWS something |
|---|---|
| It's In This Room · I Went to the Shop · You Know I Don't · Higher or Lower · The Story · Copy That | First Letter Hunt · Count It · Odd One Out · Same Sound · Word Chain · Would You Rather · Finish the Sentence · Don't Say Yes · Silly Statues |

**Every game on the left has the parent as a player. Every game on the right drifted toward the parent as quizmaster.**

### 13b · The difficulty system was broken in three ways at once

Found by three lanes independently. `tierFor(round)` pushed to medium after 2 rounds and hard after 5, **permanently, with no way back**:

1. A four-year-old having a good time on easy got shoved onto eight-year-old content by round three.
2. An eight-year-old was bored for the first two rounds.
3. **The hard tiers are the smallest lists in the bank** — five items in several games. So the app's answer to *"we're still waiting"* was the same five hardest prompts on a loop. That is minute twelve.

And a real bug: **"Start again" never reset `state.rounds`, so a fresh session began on the hard tier.**

**⭐ The reframe that fixes it:** the tiers are an **age proxy, not a mastery ladder.** Odd One Out easy is `apple / banana / chair`; hard is `whisper / shout / listen`. Those are not one game at two difficulties — they are a four-year-old's game and an eight-year-old's game.

So the control is labelled **younger / older**, not easier/harder. "Easier" tells a child who can read it that they failed; "younger" is about who is playing. It climbs on its own for the first few rounds and then stays wherever the parent puts it.

**This dissolves Q6 (the 4–8 span) without splitting the bank and without a third question at the door** — and the parent knows their child better than any age field would, including that the same child is a different player at 5pm.

### 13c · The content pattern

**In four games the easy tier was the best-written and the hard tier was the worst.** The hard tiers had drifted into adult taste — abstract, literary, reputational — passing §9's letter (short words) while failing its spirit (nothing abstract).

Minute twelve was handing a six-year-old *"be the best in the world at something nobody cares about."*

> 🔤 **The generator rule this produces:** for a six-year-old, **"harder" means sillier and more specific. It never means more abstract.**

### 13d · Higher or Lower is back, and Closest Wins is gone

Closest Wins was a coin flip with a scoreboard: both guess once, reveal, nearest wins. No information, no feedback, no reason the second guess beats the first. And at the 1-to-100 tier an adult beats a five-year-old essentially always — while the phone kept **a visible per-person tally of it.** The one screen in the app that could show a child losing to a parent at something the parent cannot lose.

Two changes fix it: the guesser now gets **higher/lower feedback and converges**, so skill exists and a child can genuinely win; and **the keeper alternates**, so the parent plays half the time instead of refereeing all of it.

It also needs no bank — the item is now just a *range*, and the number is picked fresh inside it each round.

### 13e · Everything else that shipped

**Bugs, all verified before fixing:**

| Bug | Effect |
|---|---|
| Grid `minmax(140px)` at 320px | 288px available, two columns needed 290. **Two pixels** turned 15 tiles into a 2,300px single-file scroll on the one frame §11 says matters most. |
| Notepad state in a closure | **"All games" silently deleted your story** — via the leftmost, most reachable button on every play screen, with no confirmation. |
| `"No idea how long"` | Applied a silent 15-minute filter. The chip said one thing and the app did another. |
| Changing a chip | **Restarted the countdown from full.** And "edit length" left you on a screen with no way back. |
| `"Can't think of one"` | Called `dealItem`, so being stuck twice pushed the parent into *harder* nudges. Exactly backwards. |
| Silly Statues at `NOISE.normal` | A freeze game whose own rules are *"no talking, no laughing"* was hidden from the quiet clinic — the flagship scenario. |
| The clock at zero | Said "time's up" and did nothing, forever. |

**Changes:**

- **Hold-to-reveal.** Secrets are now held down, not toggled on. Releasing always hides. It is genuinely magic to a five-year-old, it caps how long anyone can stare at the screen *by construction*, and it closes a real hole — in You Know I Don't the word used to sit on screen where the parent could glance at it.
- **An "Again" button.** Every button in the app moved forward — "Next one", "Next number", "Next". That is an adult's model of fun. A six-year-old wants the same joke four more times, and Silly Statues and Finish the Sentence get funnier with repetition, not less.
- **It's In This Room alternates the hider.** A five-year-old changes their I Spy answer far more often than an adult does, so the honest witness was pointed at the wrong player — and it was the only way the parent ever gets to guess. They whisper it, you type it.
- **The library remembers.** Played games are marked and unplayed ones float up. `state.rounds` already existed and was being thrown away. This is *"be the dealer, not the deck"*, and it is the only thing on the shelf a printed list could not do.
- **The clock tells the truth.** The parent was told *"best guess is fine"* and the app rendered that guess as `7:42 left` in red — second-precision on an invented number, in the grammar of a bomb timer, inside an app whose job is to stop *"how much longer?"* Now: *"about 7 min left."*
- **Dark mode.** One of the four named scenarios is a car at night.
- **The app says its name.** It was in `<title>` and nowhere else.
- **"Pick one for us"** moved above the grid. The one control for the parent who does not want to choose was at the bottom of a fifteen-tile scroll.
- **The end screen hands back what you made** — the story you wrote, once, then gone. Continuity in the rear-view mirror is free; continuity promised up front is a debt.

### 13f · What was deliberately NOT built

- **A story arc, quest, or chapters.** §2 already ruled that a game with a build-up and a payoff is ruined by this app's own purpose. An arc is exactly that at session scale, plus a content treadmill in disguise, plus it destroys the 15-second explain. Two lanes reached this independently.
- **Any cross-session memory** — including remembering which items have been dealt, which is genuinely the strongest idea in the whole review because the dossier calls memory the moat outright. It is the first persistence in the app, and persistence is where complexity tends to take hold. **Do it alone, deliberately, with a "forget everything" control — not in a batch of twenty other changes.**
- **The child's name.** Cheap and lovely, but it is the first personal data in a kids-category app. **Not until Q5 (COPPA / App Store kids rules) is answered.**
- **Sound, haptics, animation, camera, microphone, motion.** Each one is the phone performing, which is the competitor.
- **A global "two rounds and swap" contest wrapper.** It imports a winner, which imports a loser, which is a small humiliation at age four.

### 13g · Still open from the review

- **Search may not earn its place at 15 games** — it costs ~150px above the fold on a 320px screen and requires knowing what you are looking for. Two toggle chips (Learning / Fun) would serve the actual job in one thumb tap. Not done: it is a judgement call, not a bug.
- **The primary button changes position every round**, because it sits under a card whose height varies from one letter to three lines. So the parent has to look at the screen to find "Next" — the exact thing §7 says to test for. The fix is a pinned bar outside the scroll area. Real, and the largest remaining structural change.
- **Word Chain requires the spelling of a word you only heard**, which a four-year-old cannot do at all. It is the clearest cut candidate in the bank.

---

## Related

- `docs/open-questions.md` — Q3 (sequence vs one long game) and Q6 (age range) both get evidence from this test
- `research/the-concept.md` §3a, §4b–4f, §5
- `CLAUDE.md` — the three build laws

---

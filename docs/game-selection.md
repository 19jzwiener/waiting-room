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

## 14 · ⭐ The six-lane loop — 2026-08-31

Joseph asked the question that started it: *are some of these games too basic for a
child today, and should they be cut or topped up?* Six Opus agents ran in three
rounds — two researching, two writing games, one auditing all fifteen against the
playground originals, one sense-checking — proposing only, with every claim
verified centrally before anything landed.

### 14a · ⭐ The finding — and an honest note on how convergent it was not

> **A game where the parent cannot lose has nothing at stake, so the only thing
> that can change between rounds is the word on the card — which means "too basic
> for a six-year-old" is not a content problem at all, and no number of items will
> ever fix it.**

Three different frameworks, three different agents, same five games at the bottom:

| Lane | Framework | Result |
|---|---|---|
| Game audit | our version vs. the playground original | **the parent cannot lose in 9 of 15** |
| Games research | why a 7-year-old wants round two | **9 of 15 are "novelty" games** — depth = list length |
| Mechanism research | gap / close / losable parent / ratchet | the five suspect games scored **lowest, independently** |

🛑 **It does NOT clear §13's two-lane bar, and the first draft of this section
claimed it did.** A later sense-check went back to the source reports and found
the seeding:

- **Research-A** got only the problem statement. That lane is clean.
- **Research-B** was handed the suspect list — its own words are *"the five games
  **the lead suspected** are exactly the five that score lowest."*
- **The audit lane** was seeded too: *"the lead guessed Word Chain and Same Sound.
  Half right."*

So this is **one independent lane and two confirmations of a shared prior** — and
a shared prior is the exact thing §13's bar exists to guard against. Worse, the
section invoked that bar while describing the prior.

Two more things the first draft tidied away:

- **The two "9 of 15" counts are not the same nine.** The audit lane enumerates
  its nine; research-A claims nine and names only five. They were reported as one
  number.
- **One lane contradiction was presented as settled.** This section says I Went to
  the Shop is weaker than §13a's table suggests. Research-B scores it *the
  strongest game in the bank*, and best in bank on the losable-parent axis — the
  exact axis. **That is unresolved, and the lead adjudicated it inside the
  paragraph claiming convergence.**

**The finding is still the best available explanation of why the bank feels thin,
and every repair made on it stands on its own merits. But it is a hypothesis with
one clean lane behind it, not a converged result, and nothing should be built on
it that a single afternoon with a real child could not check first.**

**It supersedes §13a's table.** "Does the phone hold a string" was a *proxy*. The
real predictor is **is there a way for the parent to be wrong** — which is why
Don't Say Yes is strong despite being on §13a's weak side (its `nextLabel` reads
*"They slipped — swap over"*: a losable parent, in one string), and why The Story
and I Went to the Shop are weaker than that table suggests (the phone holds the
*artifact*, not the *contest*).

🔤 **The generator rule this produces:** *harder* does not mean harder words. It
means **the rule gets harder while the content stays the same** — and the parent
must carry the harder half.

### 14b · ⭐ And the answer to "should we add more games" was NO

The loop had five paste-ready games queued when the sense-check lane stopped it:

> Nine of seventeen tiles had the defect. Adding two good ones makes it nine of
> nineteen — and `screenLibrary` sorts unplayed games **up**, so the new tiles get
> dealt first while the broken nine sit unrepaired.

Repairing nine games is ~15 string edits. Adding four is ~150 new items and four
more things that can be wrong. **And nobody has played any of it with a child.**

**The test to apply from here:** *does this game bring a mechanism the bank lacks,
or only content it lacks?*

🛑 **And then four games shipped anyway, which this record has to say out loud.**
The sense-check lane specifically said Sausages should wait for a real child. Each
of the four was justified one at a time against the mechanism test above — and
each of those arguments still looks right — but "no new games" was the round's own
conclusion, reversed four times without logging it. A later lane spotted the tell:
the heading below said *"Three games"* over a four-row table. **This is exactly how
a build re-grows into something too complex to finish, and it happened here, in the
same session that wrote the rule against it.**

### 14c · What shipped

**Four games, each argued for a mechanism the bank did not have — see the note
above on why four is three too many for one session:**

| Game | The mechanism it brings |
|---|---|
| **Act It Out** | Seated charades. The emoji carries the word, so a **pre-reader can be the one who knows** — and clumsy charades is funnier than good charades, so the developmental limit *improves* it |
| **The Secret Rule** | The picnic game. Rule induction, and the deepest use of the secret role in the bank |
| **Buzz** | The one game where a six-year-old beats their parent **fair and square at something the parent visibly tried to win**. The handicap is printed on every card — *"Grown-up buzzes on 5s too"* — because §13d killed a game for letting the phone watch a child lose. ⚠️ **It shipped the easy tier its own evidence lane said must not ship**: that lane wanted a word-substitution tier, not a smaller number range. The counter-argument lives in the code comment and was never brought into this record. And "a six-year-old beats their parent" is true of the hard tier and false of the easy one — which is what `autoTier` deals for the first two rounds at every wait length |
| **Sausages** | Every answer is *sausages*; the loser is whoever laughs. **The only losing condition in the bank the parent cannot fake, throw, or referee in their own favour** — a fake laugh reads as fake to a seven-year-old instantly. The phone holds a 4:2 turn ratio rigged toward the child, which no printed version of this game has ever done, and it is the one game a driver can play |

**The bug two lanes found:** `playCard` advanced `turn` when the card *changed*
and not when "Again" was pressed — so *"Now their turn, same sentence"* and
*"it has to be a different one"* could only ever appear on a **new** card, the one
card they do not describe. The phone held the swap rule backwards. Fixed as
`turnOnAgain`, opt-in: a global fix breaks Don't Say Yes, whose swap lives on
`nextLabel` and would announce a swap that never happened.

**Nine repairs, all data:** the child now answers first in Would You Rather and
Finish the Sentence (going second meant hearing the adult reason it out and then
agreeing, which is not answering) · Same Sound got a loss condition · Silly
Statues hands the child the caller role, which is the half of freeze a child
actually wants · Count It lost two items its own code comment had already banned
the class of · First Letter Hunt's hard tier stopped being five vowels
(*"find something starting with U"* in a clinic is undeliverable, not sillier) ·
The Story's child now whispers instead of speaking aloud, because the hiding was
asymmetric · every tier floor raised to five.

### 14d · Two guards added, both for silent failures

**The parse-integrity guard.** `test_bank.py` walks bracket depth and quote state
with **no concept of a comment** — so a `//` comment holding one unpaired
apostrophe (`the keeper's job`) opens a string that never closes, and a comment
*above* a `{` puts its commas at depth 0 and shatters the bank into phantom games.
It bit two agents and the lead, every time silently: **the suite still said "all
passing", just about a different set of games than the file contains.** It now
counts `id:` the crude way, demands the parse agree, and bails immediately —
every check below it is answering questions about a file that does not exist.

🔤 **House rule this makes permanent:** bank comments live **inside** the object
braces and contain **no apostrophes**. Write "do not", not "don't".

**The tier floor was never guarded at the documented number** — `>= 3`, not 5,
which is how `copy-that` shipped a three-item easy tier. Now 5, with the content
to match.

### 14e · What was deliberately NOT done

- **Word Chain → `playNotepad`.** The audit's headline claim, and it is **wrong**:
  `drawTurn` renders `lines.length` and an input but **never renders `lines`**, so
  the last word is not visible and the whole point is lost. It also imports typing
  into a zero-typing game.
- **Fortunately, Unfortunately.** Dropped on two independent verdicts: it is The
  Story with the secret removed, which is the wrong subtraction. It also cannot
  ship under that name — "unfortunately" is 13 letters and trips §9.
- **Say It Like** — held, on its own author's verdict: ~70% a reskin of Act It Out
  (same renderer, same reveal, same swap), an honest ceiling of about eight voices,
  and at the easy tier the parent guesses right instantly *every round* — which is
  the exact failure 14a exists to fix. Its one real argument is that it is the only
  performance game that survives a car, where neither player can watch the other.
  A scenario, not a mechanism, so it did not clear 14b's test.
- **Close Your Eyes** — held, and its own author made the case against it: the gap
  is the shut eyes, the close is the room, the referee is the room. **The phone
  contributes to none of the three.** It adds exactly one thing, whose turn it is
  to shut their eyes. Two points keep it queued rather than killed: the content is
  *the room*, which §12 calls the cheapest and most staleness-proof kind of game in
  the product, and it is the only candidate where the parent loses under
  **symmetric** rules — no handicap, they just genuinely did not look.
- **Spot the Change** — held, and the strongest thing still on the shelf. The phone
  assigns the body part under hold-to-reveal, so it holds a secret neither player
  would otherwise have, and the ratchet is the *size* of the change (a whole arm at
  easy, one eyebrow at hard), so it gets harder with no new content at all.
  **`playHideIt` does not fit it**, verified at index.html:1304-1307: on the child's
  turn the child whispers and the parent types, and for this game knowing what
  changed *is* the answer. That flow is correct in It's In This Room, where the
  parent must still locate the object — §12 built it that way on purpose.
- **Get to Twenty-One** — the standing argument for a seventh renderer, to be
  decided alone the way §13f says persistence should be.

### 14f · Still open

- **Word Chain: cut or keep.** Two lanes say cut, for different reasons. §13g's
  reason (spelling) is wrong — the real one is *final-phoneme isolation*, a 5–6
  skill, so it bites five-year-olds too. The stronger argument: **an adult never
  runs out of words starting with R, so the round's only possible ending is the
  child failing** — verbatim why §13d cut Closest Wins. **Joseph's call.**
- **Count It** is the audit lane's cut candidate instead: smallest pool, third
  room-scanning game of nineteen, on ground It's In This Room already owns.
- **An optional `turns` line in `playSecretToChild`** — one renderer change,
  fixes three games. Best renderal value found; not taken this round.
- **Buzz at 320px** — a three-line rule card is ~180px and pushes the button
  further below the fold. Check it in `preview.html` before it goes anywhere.
- **The whole thing is still desk reasoning.** The bank went 15 → 19 without a
  single child playing any of it. As research-A put it: *this should change what
  gets built next week; it should not change what anybody believes.*


### 14g · Round four — the round that measured things, and then said stop

Five more lanes: a re-audit against 14a's predictor, an adversarial check on
everything round three shipped, the two deferred renderer changes, a **measured**
analysis of the long wait, and research on the thesis risk. The three most useful
outputs were all corrections, two of them to work shipped hours earlier.

#### The bugs round three introduced, and the ones it missed

| Bug | What it did |
|---|---|
| **`turnOnAgain` parity** | A turnOnAgain game runs a sequence across **one** card, but `advance` still incremented — so pressing "Next" alone dealt a **brand-new card labelled "same sentence"**. A new card now restarts the sequence. |
| **Same Sound had no reachable loss** | `explain` said made-up words count, so nobody can ever get stuck, so *"Somebody got stuck"* described an impossible event. Rebuilt as an **asymmetric rule** — a made-up word is fine from the child and not from the grown-up — which is the only handicap a six-year-old cannot see through. |
| **Silly Statues' tally was dead** | It counted rounds where **nobody** lost, in a game where somebody always loses, and reset every round. It would have read 0 all session. Deleted. |
| **Odd One Out was made worse** | It got `turnOnAgain` without the child-first flip its two siblings got, so the child picked *after* the adult took the obvious answer. Flipped. |
| **`playPattern` dealt twice per visible round** | It deals on the half of the round that shows no pattern, burning the item unseen **and** advancing `state.rounds`, so Copy That reached the hard tier in half the plays every other game needs — §13b, still live in one renderer. |

**And "Again" was declined for the hold-to-reveal renderers**, correctly:
`holdToReveal` already redraws on release, so the pattern is *already* infinitely
repeatable with no button. §14f's claim that the `playSecretToChild` change fixes
three games was also wrong — it fixes **two**. You Know I Don't has no swap: the
child holds the secret every round, which is the title.

#### ⭐ The escalation ratchet points the wrong way — two lanes, independently

`autoTier` climbed on a **per-game round counter** with no view of the clock. The
block of comment directly above it says the tiers are an **age proxy** — and a
round counter cannot be one, because *a child does not get older during a wait,
they get tired.* That argument needs no citation. The measurement:

| parent behaviour | easy | medium | **hard** |
|---|---|---|---|
| never switches game | 7% | 10% | **69%** |
| switches every 5 rounds | 31% | 43% | 12% |

> **The app got harder in exact proportion to how tired everybody was** — because
> the parent who stays in one game is the one who ran out of energy to browse.

The published evidence points the same way: continuous attention runs ~29.6 s in
children against 76 s in adults, and over a six-minute task children decline
−27.4% while adults decline −2.5%. The fatigue is **asymmetric and arrives inside
six minutes**, and the parent has no cue because it did not happen to them.
Fixed: the climb now caps at medium once the wait is past halfway, using the clock
the app already keeps. The parent's younger/older control still overrides in both
directions. **Guarded**, because nothing else would have noticed it going.

#### What the measurement found that nobody had looked at

- **~39% of the bank is unreachable.** `autoTier` terminates on hard and never
  returns, so an un-nudging parent only ever sees *2 easy + 3 medium + all hard*
  — 128 of 329 dealable items stranded.
- **An item repeats at deal #13** (median; range 11–16). At 30 s–2 min a round, a
  round would have to run over **three minutes** for that to fall outside a
  40-minute wait. Switching games every 5 rounds drops the repeat probability
  from ~0.85 to ~0.02.
- **The length question has two real answers.** The largest `needsMinutes` is 12,
  so 15 / 30 / 40 / "no idea" produce a **byte-identical shelf**. Three of the
  five buttons on the first screen change nothing.
- **Both controls a tired parent reaches for are `Math.random()`.** "Pick one for
  us" is `randomOf(fits)` — the unplayed-first sort does not touch it — and
  `state.opened` is set on **view**, not play, so browsing burns the unplayed flag
  of every tile it passes. That flag is the library's only memory.
- **13 of 19 games forget whose turn it is** when you tap "All games" and come
  back, because `turn`, `count`, `keeper` and `leader` are closure locals. One tap
  silently restarts **Sausages' 4:2 ratio, Buzz's parity flip, and Higher or
  Lower's alternating keeper** — the three specific repairs §13d and §14c shipped.
- **Three games never deal at all** (`playNotepad` deals once per session,
  `playHideIt` only peeks) — correct, since their content is the room or the list,
  but it means §12's bet is now measurable: **It's In This Room, I Went to the Shop
  and The Story have a flat staleness curve across 40 minutes and cost one bank
  item between them.** They are the only three games that cannot suffer minute
  twelve.

🔤 **The rule this produces:** *minute twelve is a sequencing problem, not a
content problem.* Topping up every hard tier — about 35 new items, a third of a
year of item-writing — moves the median first repeat from deal #13 to #16. **Three
rounds.** §14b's "repair beats adding" now has a number attached.

#### The thesis risk got its first real number

**44% of US parents of 0–8 use screens "to keep their child occupied when in
public (e.g. doctor's office)"** — the risk, measured, in this product's exact
setting. From the same instrument, **56% use screens "to bond with or relax
together"**, so co-play is not niche either (Common Sense Census 2025, n=1,578,
probability panel, ±2.9%).

🛑 **And the strongest published argument against this product:** *Supermarket
Speak* (2015, n=71) is the closest existing test of this exact mechanism — a
scripted line for the adult, delivered at the moment of waiting. It worked in the
low-income store (5.60 vs 1.53, p=.001) and **did nothing in the middle-income
stores (4.77 vs 4.65, p=.92)** — where the paying customer for an ad-free paid app
lives. Underpowered, so not fatal. It belongs in CLAUDE.md's risk table.

**Also not written down anywhere before:** the real competitor may be **the
parent's own phone**, not the child's cartoon. Nothing in the design is aimed at
that.

#### 🛑 The verdict: stop looping

The sense-check lane was asked whether more rounds help, and the answer is
evidenced rather than rhetorical:

> Count §14c's nine repairs against §14a's finding: **one of the nine targets
> losability, and the cannot-lose nine are still nine.** The ratio improved 9/15 →
> 9/19 purely by dilution, which §14b explicitly says is not the fix.

Four rounds produced an excellent diagnosis and then largely did not act on it.
Every lane now reasons from the same four documents; a fifth round is a fifth
reading of the same file. **The three questions actually left — does a six-year-old
want a losable parent, is Word Chain worth keeping, is I Went to the Shop the
strongest game in the bank or a defective one — are all settled by one afternoon
with a child and none of them by an agent.**

#### Applied — Joseph said do the fixes

1. ✅ **"Pick one for us" prefers unopened**, and `state.opened` moved from
   `screenExplain` into the Start button. Browsing with "Something else" used to
   burn the unplayed flag of every game it flashed past, corrupting the library's
   only memory.
2. ✅ **A used-up tier spills DOWN instead of reshuffling.** Measured against the
   real bank, with the suite's own parser: **median first repeat moved from deal
   #13 to #20**, worst game from #11 to #16, range 11–16 → 16–29. All 329
   dealable items are now reachable without the parent touching a control; about
   a third of them were stranded before. Down only, one step at a time.
3. ✅ **`turn`, `count`, `keeper` and `leader` moved into `state.play`.** They were
   closure locals, so one tap on "All games" — the leftmost button on every play
   screen — silently reset them. That is Sausages' 4:2 ratio, Buzz's parity flip
   and Higher or Lower's alternating keeper, i.e. three of the repairs this
   session shipped, undone by the most reachable button in the app. **Guarded**,
   because this is the second time closure-held state has caused this exact class
   of bug (§13e was the first, with the story the notepad deleted).
4. ✅ **The deck is capped.** Eight rounds into one game, "All games" relabels
   itself *"Try a different game"*. Staying put gives ~85% odds of a repeated item
   in a long wait; switching drops it to ~2%. This is the first place the app
   actually performs *be the dealer, not the deck*.

#### ❌ Not applied — cutting the length question to two chips

The analysis was right that the length question does not change the **shelf**:
the largest `needsMinutes` is 12, so 15 / 30 / 40 / "no idea" are the same set of
games. But it does not follow that the question is a lie, and cutting it would
break two live things:

- **`state.minutes` sets `state.endsAt`,** which is the countdown the parent
  actually reads — *"about 7 min left"*.
- **The new tier cap keys off it.** `lateInTheWait()` compares time remaining
  against the total, so collapsing 15/30/40 into "longer" would leave the
  escalation with nothing to measure halfway against.

So the question earns its place through the clock, not the shelf. The honest
version of the finding is narrower: **`needsMinutes` tops out at 12, so no game is
gated on a long wait** — which is worth knowing, and is an argument about the
bank, not about the opening screen.

#### Decided — flagged, not cut

**Word Chain and Count It were both recommended CUT** by the re-audit, with
specific evidence in §14f. **Joseph's call: keep them, and mark them.** Each now
carries a `WEAK` comment inside its object in `index.html` giving the argument
against it *and* the smallest change that would fix it — `grep WEAK index.html`
finds them.

The reasoning is worth keeping: a game that is weak but present can be repaired
by the next person who opens the file, and the note tells them how. A game that
is cut is a decision nobody can revisit without reading the git history. **This
is the same instinct as build law 3 — keep something showable — applied to a
game rather than to the app.**

The marker is deliberately **developer-facing only**. Nothing in the UI tells a
parent that a game is second-rate; that would be the app arguing against its own
shelf in front of the customer.

#### Held, ranked, for whenever the code is next opened

*(1–4 below are done — see above. Kept for the reasoning.)*

1. **"Pick one for us" prefers unopened** (~2 lines), and move `state.opened` from
   `screenExplain` into `game.play` so browsing stops corrupting it.
2. **Spill the tier DOWN when a tier wraps** rather than restarting (~4 lines) —
   moves the median first repeat from #13 to #20 and recovers all 128 stranded
   items at zero content cost. ⚠️ Down only; hard→easy in one jump is the §13b bug
   in a new hat.
3. **Move `turn`/`count`/`keeper`/`leader` into `state`** (~6 lines), the way
   `playHideIt` already reads `state.held`. Fixes 13 of 19 games.
4. **Cap the deck** — after ~8 rounds in one game, relabel the ghost button *"Try
   a different game"*. Largest measured effect in the analysis, and it is literally
   *be the dealer, not the deck*, which the app does not currently implement.
5. **Cut the length question to two chips.** It presently lies about mattering.
6. **Two cuts, still Joseph's call:** Word Chain and Count It, both recommended CUT
   by the re-audit with specific evidence, both held because deleting content is
   the owner's decision, not the loop's.


---

## Related

- `docs/open-questions.md` — Q3 (sequence vs one long game) and Q6 (age range) both get evidence from this test
- `research/the-concept.md` §3a, §4b–4f, §5
- `CLAUDE.md` — the three build laws

---

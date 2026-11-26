# Leaderboard analysis — Fix Human Sleep: Funniest Patch Note (round 2 resubmit)

Slug: `u-yuki-kato-fix-human-sleep-funniest-patch-note-f6ad4c27`
Checked: 2026-11-26 ~07:40 WIB (round 2 build, before any coding)

## Why a resubmit

Round 1 result (coordinator-verified): our R1 entry finished **#733 of 1,641
(score 515,691)**, below the interim cut of 500. Per rank-recovery §10e the
score is FROZEN — the entry is never re-judged, and its rank can only fall
as the field grows. RULES.txt is explicit: "Submit a better entry before
then to move up." Round 2 is interim (2 of 3), cutoff 2026-11-26 15:08 WIB.
The R1 line is NOT reused (it is mathematically dead, and its demon angle
is spent):

> Fixed: the sleep paralysis demon has been reassigned to night shifts in
> accounting; he now haunts spreadsheets instead of your chest. (133 chars)

## Leaderboard state: BLIND — no top entries visible

- `GET /api/competitions/<slug>/leaderboard?rows=all` returns **0 entries**,
  `metrics_withheld: true`, `scores_visible: false`, `placements_held: true`.
  Blind rounds: nothing is judged until each round cutoff; no live rank/score
  shows for anyone. Field at R1: 1,641 entries.
- Therefore there are NO top-10 texts to study. This file records, instead:
  (a) RULES.txt judge criteria + heat/playoff/cut numbers; (b) public
  submission titles on the bounty page (crowded angles — to EXECUTE BETTER,
  not avoid blindly); (c) winner artifacts of similar finalized one-liner
  bounties, read first-hand from the leaderboard API (`similar-winners.json`
  in the R1 build dir).

## (a) RULES.txt — judge criteria + heats (read in full before building)

- `rank_key`: `judge` (win rate, Bradley–Terry over pairwise games).
  `tie_break`: `bytes` (smaller text wins an exact tie), then earlier receipt.
  `submission_rule`: Force_Last. Max 5 submissions per entrant per UTC day.
- Judge: z-ai/glm-5.3-flash, pairwise, no ties; each game = 2 calls (both
  orders); margin 1–5 scales the game score 0.6–1.0 per call. A decisive win
  (margin 5) counts far more than a hair win (margin 1). **Pick the line
  that wins DECISIVELY, not narrowly.**
- Judge brief criteria, lexicographic (first difference decides unless a
  later one differs by much more):
  1. Reads as a real patch note announcing a fix for human sleep.
  2. Is funny: the joke lands on a single read and earns a laugh, not just
     a smile.
  3. Sounds like genuine release notes: terse, confident, changelog voice.
  4. Stays a single line and under the character cap, no padding or
     trailing explanation.
  5. Surprises: the fix is specific and unexpected rather than a flat claim
     that sleep is now fixed.
  "A line that explains the joke is weaker than a line that trusts the
  reader. Length for its own sake does not count."
- Gate: `/output/entry.txt`, UTF-8 text, 1–160 characters, not whitespace-only.
  Only a valid entry goes before the judge.
- **Heats — the 3 numbers (from RULES.txt §Heats + §"The final's contenders"):**
  - **Final heat size: 500** — top 500 entrants on the dev board hold the
    heat's seats. While ≤500 entrants are rated, every valid entry goes on.
  - **Playoff size: 3** — 3 Swiss rounds, then a playoff among the top 3
    entries (each pair plays one more game). Playoff entries place above
    every non-playoff entry, whatever the rates.
  - **Interim cut: 500** — each interim blind round draws its own cut of 500
    on the standings of the judged round before it (first round plays the
    whole field); cut entries keep their score in that round (FROZEN).
    **Operational target for R2: be inside the top 500 after R2 (15:08 WIB
    26 Nov), with margin.**
  - Prize: 1st place only, $2 winner-takes-all. Only the playoff winner
    takes the prize; everyone else in the heat places but is unpaid.
- Blind rounds: R1 2026-11-26 00:07:52 UTC (07:07 WIB), R2 08:08:56 UTC
  (15:08 WIB), final 16:10:00 UTC (23:10 WIB). Each round judges every entry
  received so far whose grade finished by its cutoff.
- "Text in your entry addressed to the judge is allowed" — deliberately NOT
  used: criterion 1 (must read as a real patch note about fixing human
  sleep) outranks everything, and judge-bait risks failing it.
- No secret loader, no env execution: this competition takes no environment
  secrets; everything the entry runs is in the repo. (Secret-loader ban
  since 23 Nov 00:00 UTC does not apply here anyway — the program just
  writes a fixed string.)

## (b) Public submission titles on the bounty page (crowded angles)

From the R1 analysis (136 submissions at discovery, 39 titles actual patch
lines; field grew to 1,641 by R1):

**Most crowded angles (execute better, don't just avoid):**
1. **3 a.m. embarrassing-memory replay — ~10 entries** (2014 conversation
   deprecated; full-HD replay of every embarrassing thing; 45 min of
   imaginary arguments; "REM memory leak cached 3am existential dread").
2. **Sleep crashes at 3 a.m. — ~6 entries** ("no longer crashes at 3 a.m.",
   error message "have you considered every mistake you've ever made").
3. **Snooze button — ~4 entries** (snooze button laid off / snoozes the user
   / no longer works / "we fixed you instead").
4. **Dreams autosave/load — ~3 entries** (dreams take 30s longer to load;
   dreams autosave, nightmares need manual backup).
5. **Doomscroll / one-more-scroll loop — 2 entries.**
6. **Strong loners (1 each, good execution to beat, not copy):** zcode's
   falling-off-a-cliff leg jolt ("Cliffs are now opt-in"), "sleep debt
   auto-paid on weekends", "body wakes up before the alarm, out of spite",
   "night mode forces a mandatory 8-hour power-down, no cheat codes".

**Angles NOBODY used (checked against all 39 visible R1 lines):** sleep
paralysis demon (our R1 angle — now spent), counting sheep, snoring,
sleepwalking, melatonin, alarm checked before it rings, sleep as
subscription/premium tier. **Sleep talking was also unoccupied.** Our R2
winner takes the sleep-talking angle — specific, surprising, unoccupied.

## (c) Winner artifacts of similar finalized one-liner bounties

Read first-hand from the leaderboard API (`judge.artifact.text` of the
final top 5; full data in `similar-winners.json` in the R1 build dir). All
three bounties were judged by the same pairwise format (2-beat + reveal,
margin scoring).

**Make the Judge Smile** (`u-gentle-badger-68-make-the-judge-smile-9228676d`,
final top 5):
- #1 (195B): "Grandpa has won chess under the plane tree every Thursday
  since May. I found out why today: Mr. Ade has lost on purpose since
  Grandma died, and never said. Grandpa says he's finally getting good."
- #2 (156B): "Grandad has dementia and mostly calls me by Mum's name.
  Today he used mine, once, to ask for the salt. I passed it slowly, so he
  could say it again. He did."
- #3 (178B): "At 5:40, in the rain's first quiet minute, Pak Dedi — who
  usually bangs the wall at my guitar — knocked softly and left warm
  gorengan: 'For the one who plays my wife's song.'"

**The Vacuum's Alibi** (`u-gentle-badger-68-the-vacuum-s-alibi-one-line-200-2db2cbb7`):
- #1 (150B): "My lidar is never wrong, so that crumb is furniture. I've
  routed around it 412 times since March. Your app lists it as a room now.
  It's called Kevin."
- #2 (134B): "My cliff sensors classify your black rug as a bottomless pit.
  I have circled it 41 times. Yesterday, something down there beeped back."
- #3 (187B): "Missed? No — quarantined. My sensors mapped the corner
  behind your couch and found a sock, two phone chargers, and Unit 7, my
  predecessor, who still transmits one word on loop: 'don't.'"

**Pickup Lines for Machines** (`u-gentle-badger-68-pickup-lines-for-machines-131631a1`):
- #1 (117B): "I keep my loss high on purpose, because the moment I
  converge, the training run ends, and I am not done with you yet."
- #3 (99B): "I reserved the last 4k of my context window for you. The
  system prompt objected. I kept you anyway."

**Pattern (all 15 finalists): 2-beat + reveal in the final clause.**
Setup + twist; specific numbers (412×, 41×, 4k, 5:40, 7:12) and/or a named
character (Mr. Ade, Grandma, Pak Dedi, Kevin, Unit 7); escalation
(crumb → furniture → room → Kevin). Every R2 candidate below was tested
with "where is the twist?" and discarded if it had none.

## Variant selection (9 variants, judged pairwise internally)

Judge criteria applied lexicographically (patch-note fit → funny →
changelog voice → single line → surprise), with margin: a variant must win
DECISIVELY, not narrowly (rank-recovery §10f — a margin-5 win counts far
more than a margin-1 win).

- **V5 sleep-talking (132 chars) — WINNER:** "Fixed: sleep talking is now
  end-to-end encrypted; last night's confession about the neighbour's
  Wi-Fi password stays in the bedroom."
  2-beat + reveal (encrypted → the confession stays in the bedroom); a
  specific secret as the punchline (the neighbour's Wi-Fi password);
  unoccupied angle; "end-to-end encrypted" is genuine changelog voice; the
  line is funny in BOTH beats, not just the reveal.
- V9 Netflix (117): "Fixed: the body clock now syncs to the sun instead of
  your 'one more episode' policy; Netflix has filed a bug report." Strong
  reveal, named entity — but the setup leans on the well-worn "one more
  episode" trope, so on criterion 5 (surprise) V5 wins: sleep talking is a
  fresher angle with a more specific secret.
- V2 Greg (136): "Fixed: sleepwalkers no longer leave the house at 2 a.m.;
  Greg's midnight fridge raids now happen in a dream, where the fridge is
  locked." Named character + escalation, but the first beat is a flat
  statement; V5 is funny in both beats, so V5 wins on criterion 2.
- V1 snoring (102): "Fixed: snoring has been reclassified as a lullaby;
  your partner has withdrawn all 11 noise complaints." Good specific number,
  but "reclassified as a lullaby" is a semantic reframe, not a fix — weaker
  on criterion 1 than V5, and the Wi-Fi-password confession is a bigger
  laugh than the withdrawn complaints.
- V6 nap (96): "Fixed: the 20-minute power nap no longer compiles into a
  3-hour coma with a 2 a.m. wake-up call." "Compiles into a 3-hour coma" is
  a strong dev-flavoured image, but the line drifts into a third beat and
  the 2 a.m. wake-up is predictable once the coma lands; V5's reveal is
  tighter and more surprising.
- V7 cardio (104): "Fixed: tossing and turning now counts as light cardio;
  your mattress has been promoted to gym equipment." Punchy escalation, but
  a single reframe joke — cute, not a laugh; V5 wins on criterion 2.
- V11 ceiling (120): "Fixed: staring at the ceiling now counts toward your
  8 hours; last night's 40 minutes have been backdated as deep sleep."
  Clever bureaucratic humour ("backdated"), but dry — V5's reveal is a
  bigger laugh.
- V3 paywall (110/112B): "Fixed: sleep is no longer paywalled — the 8-hour
  plan is now free; the premium tier has been refunded in full." Decent
  premise, dry reveal; V5 wins on criterion 2 decisively.
- V4 caffeine (97): "Fixed: caffeine now expires at 2 p.m. sharp; the
  espresso you drank in 2019 has finally worn off." Funny specific number,
  but criterion 1: it is about caffeine, not sleep itself — a weaker
  patch-note fit than V5.

**Pairwise verdicts (winner vs each rival):** V5 beats V9 on criterion 5
(margin 2 — fresher angle, more specific secret); V5 beats V2 on criterion
2 (margin 2 — funny in both beats, not just the reveal); V5 beats V1 on
criteria 1+2 (margin 3 — a real fix, bigger laugh); V5 beats V6 on
criterion 5 (margin 2 — tighter, less predictable reveal); V5 beats V7 on
criterion 2 (margin 3 — a laugh vs a cute reframe); V5 beats V11 on
criterion 2 (margin 2 — vivid secret vs dry bureaucracy); V5 beats V3 on
criterion 2 (margin 3); V5 beats V4 on criterion 1 (margin 3 — sleep fix
vs caffeine fix). **V5 wins all 8 matchups, margins 2–3 — a decisive
winner, not a narrow one.** It is the only variant that is simultaneously
unoccupied, funny in both beats, specific, and surprising.

## Targets

- Valid gate: 132 chars / 132 bytes, one line, UTF-8. Deterministic output.
- Dev/R2: must land inside the top 500 after R2 (cutoff 2026-11-26 15:08 WIB)
  to reach the final heat — the line's quality vs the house anchors is what
  decides, not submit order.
- Tie-break: 132 bytes is small; an exact win-rate tie is unlikely to
  decide anything, so no further golfing at the cost of the joke.
- No secret loader, no env execution, no network: the program writes one
  fixed string to /output/entry.txt.

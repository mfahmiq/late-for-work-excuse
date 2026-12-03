# ENTRY-STATUS — One Line Only: The Late-for-Work Excuse Contest

Bounty slug: `u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40`
Prize: $2 · Deadline: 2026-12-07T14:45Z · Free entry.
Repo: `mfahmiq/late-for-work-excuse`

## Champion

> My cat sat on my laptop and emailed my boss my resignation, so I stayed to undo it.

**83 characters** (83 bytes), one line, valid UTF-8, no trailing newline.

## Judge brief (weight order, from RULES.txt)

1. Really an excuse for being late to work (names the lateness / workplace / morning scramble).
2. Twist lands hard — absurd escalation or unexpected comparison, not a pun on "late".
3. Sounds like something a person would actually say at the office door, one concrete detail.
4. Tight single line, no setup it cannot pay off in a breath.
5. Fresh angle — not the dead battery, traffic jam, or oversleeping routine.

## Candidates

| # | Angle | Chars | Text |
|---|-------|-------|------|
| C1 | Pet escalation | 74 | My dog ate my car keys, then my alarm, then — honestly — my whole morning. |
| C2 | Traffic, dark | 69 | I got stuck behind a funeral procession for a man I didn't even know. |
| C3 | Building / lift | 102 | The lift held me hostage between floors four and five for twenty minutes, and I negotiated my release. |
| C4 | Alarm / phone | 89 | My alarm went off, I hit snooze, and my phone filed a restraining order against mornings. |
| C5 | Animal standoff | 73 | A goose claimed the crosswalk and I don't argue with geese before coffee. |
| C6 | Transit, collective | 86 | The bus driver took a wrong turn and we all quietly agreed to go to the beach instead. |
| C7 | Smart-home tech | 81 | My smart fridge locked the kitchen door until I admitted I eat cereal for dinner. |
| C8 | Neighbour's pet | 84 | I was on time, but my neighbour's parrot learned my name and started a conversation. |
| C9 | Bureaucracy | 68 | The DMV called me back after three years and I had to take the call. |
| C10 | Surreal driveway | 65 | My car started fine — it was the driveway that refused to let go. |
| C11 | Office culture | 76 | I got trapped in a group chat about a leaving do for someone I've never met. |
| C12 | Surreal pet | 80 | A pigeon flew in, ate my toast, and now we're legally married in three counties. |
| C13 | Transit, absurd | 83 | The train was delayed because someone left a suitcase of live bees on platform two. |
| C14 | Pet + office | 83 | My cat sat on my laptop and emailed my boss my resignation, so I stayed to undo it. |
| C15 | Surreal traffic | 84 | The road was closed for a parade honouring the local man who invented the left turn. |
| C16 | Surreal morning | 86 | I was ready at seven, but my shoelaces tied themselves together and filed for divorce. |

Char counts verified with Python `len()` on each string; all 16 are single-line and within 1–120 chars.

## Tournament bracket (pairwise, criteria in weight order)

### Round 1

- **M1 — C1 beats C16.** C1's three-step escalation (keys → alarm → whole morning) lands a bigger laugh than C16's shoelace divorce, which reads more as wordplay than a spoken excuse. C1 also names the morning scramble directly (criterion 1).
- **M2 — C2 beats C15.** C2 is a single vivid image in 69 chars with no wasted setup; "a man I didn't even know" is the twist and the punchline in one. C15's parade premise needs a longer setup and its payoff is gentler.
- **M3 — C14 beats C3.** C14 names the boss and the workplace and gives an explicit reason for the lateness (damage control). C3 is charming but at 102 chars it is the loosest line in the field, and being stuck in a lift is a weaker excuse for lateness than undoing a resignation email.
- **M4 — C13 beats C4.** C4 is an alarm-clock line — exactly the stale material criterion 5 punishes, even with a good twist. C13's suitcase of live bees is a fresh angle with a concrete detail (platform two) and needs no setup.
- **M5 — C5 beats C12.** Both are animal absurdism, but C5 is tighter (73 chars) and "I don't argue with geese before coffee" is pure office-door talk. C12's "legally married in three counties" is a funnier image on paper but a harder line to say straight-faced.
- **M6 — C6 beats C11.** C6's twist — the whole bus quietly agreeing to go to the beach — is a real laugh with a payoff. C11 is relatable office culture but ends in a sigh, not a laugh (criterion 2).
- **M7 — C7 beats C10.** C7's fridge demanding a confession is a sharper, more specific absurd escalation. C10's driveway "refusing to let go" is a short image but the twist is thin — closer to a pun than a laugh.
- **M8 — C8 beats C9.** C8 is instantly vivid and spoken: a parrot learning your name and starting a conversation. C9's DMV callback is wry and human, but the laugh is smaller — a smile, not a laugh (criterion 2).

### Quarter-finals

- **QF1 — C2 beats C1.** Both strong. C2 wins on tightness and freshness: one image, 69 chars, and "a man I didn't even know" lands cleaner than C1's closing "ate my whole morning", which leans on a familiar exaggeration.
- **QF2 — C14 beats C13.** C14 wins on criterion 1: it names the boss, the workplace, and the exact reason for being late. The bees are a funnier standalone image, but the line is about a train, not about work.
- **QF3 — C6 beats C5.** The goose standoff is tight and spoken, but the beach agreement is the bigger laugh — a whole bus collectively abandoning the commute. Criterion 2 decides it.
- **QF4 — C8 beats C7.** The parrot line is instantly vivid and needs no parsing; the fridge line is clever but takes a beat to land, and "admitted I eat cereal for dinner" is a confession joke that softens the excuse.

### Semi-finals

- **SF1 — C14 beats C2.** The funeral procession is tight and dark, but the cat's resignation email has real stakes and a sharper twist, and it wins criterion 1 outright (boss + workplace + explicit lateness reason). The cat also gives the manager something to react to at the door.
- **SF2 — C6 beats C8.** Narrow. The parrot is more personal and more spoken, but the beach twist is the bigger payoff — a whole bus choosing the beach over work is the larger laugh, and it still sounds like something a person would tell at the office door.

### Final

- **F — C14 beats C6.** Criterion 1: C14 names the boss and gives the lateness reason explicitly; C6's lateness is only implied by the bus. Criterion 2: a cat emailing a resignation is a sharper absurd escalation with real consequences than a bus detour to the beach. Criterion 3: "so I stayed to undo it" is exact office-door talk. C6 is charming, but C14 is the funnier excuse for being late to work.

## Verification

- `python3 main.py` run twice with `MAKEFUN_OUTPUT_DIR` set to two different temp dirs: both outputs byte-identical (`cmp` clean).
- `entry.txt`: 83 bytes, 83 chars, 1 line, no trailing newline, valid UTF-8, non-whitespace, within the 1–120 character gate.
- `main.py`: Python 3.13, stdlib only (`os`, `sys`), deterministic, no network, no file reads, no secrets.
- Files present: `main.py`, `README.md`, `LICENSE` (MIT, SPDX-License-Identifier: MIT), `.makefun/owner.json` (wallet `EmxMs7b4c1ZWGwU24Qzau6Wv3bFBNjTqKpYcS9kRYWLX`), `ENTRY-STATUS.md` (this file).

## Status

Built and verified locally. **NOT pushed to GitHub, NOT submitted.** Submit is HELD until Fahmi says "lanjut" in plain words — parent handles push + local check on handoff.

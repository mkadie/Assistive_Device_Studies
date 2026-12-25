# Eye tracking

*Status: **partly tested**. 125 visitors with v1.0 hardware, Maker Faire Bay Area, September 2026. The next stage is proposed.*

**In one sentence:** can a low-cost camera and board tell where a person is looking well enough to choose from a speech board,
with breath to click, and can it stop failing the one person in ten it now fails?

**Hardware, software and engineering notes:** [Uno-Q-Eye-Tracking](https://github.com/mkadie/Uno-Q-Eye-Tracking).

## Stage 1: what we have

People sat down, looked at nine points to calibrate, and played a game by looking. **[Full results](maker-faire-2026.md).**

| | |
|---|---|
| visitors, throws | **125, 2413** |
| typical error (median) | **6.26°**; practised developer 3.27° |
| visitors at 10° or better | **87%** |
| **visitors who got nothing at all** | **10%** |
| why | **head turned more than about 20°**: 5% of readings valid, against about 70% below 15° |
| moving after calibration | error grew from 5.3° to 8.9°; half of all visitors moved |

**What it does not show.** These were fair visitors, not people who need the device. It was one weekend, on one kind of set-up.
A third day recorded nothing, and nobody noticed at the time.

**Said plainly:** we found no record, in the repository, of what visitors were told about the recording or of an ethics review.
The published file has no names, faces, pictures or sound; it does have head angles, distances and exact times. It is still in the
public hardware repository. Whether it stays public under our [rules](../../RULES.md) is for the author, and perhaps a review
board, to decide. New sessions follow the rules from the start.

## Stage 2: proposed

**Where and how much:** 1 to 3 hours a week with Challenger Memorial. *Proposed by the author; not yet agreed with them.* If any
of the people there are under 18, or cannot agree for themselves, the review must cover that first.

| question | how | what would answer it |
|---|---|---|
| **1. Does a "face me" cue rescue the one in ten?** | the screen says "turn to face me" beyond 15°. By lot, half get the cue | fewer people with nothing. To see 10% fall to 2% takes about **134 people in each half**, so this needs another fair |
| **2. Do people get better with practice?** | the same people, weekly, 6 to 12 weeks | each person's error over the weeks. This is what weekly visits are good for |
| **3. Can they say what they mean?** | choose words on a speech board, six large cells, breath or a switch to click | right choices per minute, false choices, effort |
| **4. Glasses with a head marker instead?** | same people, same board | which each person prefers, and why |

**A weekly visit, 45 minutes each, two people an hour at most:** settle and agree again (5), calibrate (5), board (15), rest (5),
second way (10), talk (5).

**Before the next session of any kind:** a light that shows that it is recording, and a check at the end that something was kept.

## Hardware and cost

| part | about |
|---|---|
| [Arduino UNO Q](https://store-usa.arduino.cc/products/uno-q) | $59 (2 GB) or [$79 (4 GB)](https://store-usa.arduino.cc/products/uno-q-4gb) |
| Logitech C920x webcam | $60 to $70 *(from memory; check)* |
| powered hub, lamp, stand | $15 to $50 *(guess)* |
| **one eye tracker** | **about $130 to $200** |
| Sip-N-Puff, for clicking | $21 to $45 more |

| stage 2 | estimate |
|---|---|
| 12 weeks at 1 to 3 hours | 12 to 36 hours on site, by two people |
| preparation and analysis | about the same again |
| second eye tracker, as a spare | $130 to $200 |
| ethics review; thanks or payment to participants | not known: ask |

## Risks

Tired or dry eyes (short turns); bright lamp near the eyes (**its safety for long use must be checked against the lamp's data
first**); disappointment when it does not work for someone, so never call it a failure of theirs; and a camera in the room: it
keeps no pictures, and we say so.

## What must happen before stage 2

- [ ] the partner has agreed, in writing
- [ ] an ethics board has been asked, also about the first data set
- [ ] the cue, the recording light and the end check are built
- [ ] lamp safety checked

## History

* 2026-09-25 and 26: stage 1.
* 2026-12-25: moved here from the hardware repository, which now links here. Stage 2 drafted.

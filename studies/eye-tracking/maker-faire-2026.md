# Maker Faire Bay Area, 25 and 26 September 2026: 125 visitors, 2413 throws

> Moved here on 2026-12-25 from `RESULTS.md` in [Uno-Q-Eye-Tracking](https://github.com/mkadie/Uno-Q-Eye-Tracking), under
> that repository's MIT licence. The words are as written then, except the last section, which was shortened so that it does
> not point to one visitor. A "throw" is one aimed shot in the game; the "developer" is the project's author.

The first data from people who are not the developer. `analyse_study.py` over
`study_data/bff_gaze_study.jsonl`. All times America/Los_Angeles — **the board
logs UTC and the faire is PT**, and mixing the two invents a day that does not
exist (it briefly showed "49 Sunday sessions" that were Saturday evening).

## THE RIG RAN THREE DAYS AND CAPTURED TWO

| day (PT) | sessions | throws | valid | p50 | p95 | clock | hrs |
|---|---|---|---|---|---|---|---|
| Tue 22 Sep | 3 | 54 | 92% | 6.03 | 14.75 | 19:40–20:02 | 0.4 |
| Wed 23 Sep | 1 | 39 | 97% | 5.23 | 8.36 | 17:18–17:20 | 0.0 |
| Thu 24 Sep | 6 | 92 | 92% | 4.41 | 7.79 | 16:13–16:37 | 0.4 |
| **Fri 25 Sep** | **26** | **541** | 51% | 6.06 | 17.41 | 10:14–13:31 | 3.3 |
| **Sat 26 Sep** | **99** | **1872** | 54% | 6.74 | 22.27 | 09:33–23:50 | 14.3 |
| Sun 27 Sep | 1 | 10 | 50% | 5.78 | 8.84 | 00:32–00:33 | 0.0 |

Tue–Thu are the developer. **Friday and Saturday are the faire: 125 sessions,
2413 throws.** The Sunday row is one session at 00:32 — Saturday night rolling
past midnight, not a third day.

**SUNDAY CAPTURED NOTHING.** The last throw is Sun 00:33 PT and the last
successful network time sync is Sun 01:02 PT; after that the board never
recorded another session. No session carries the frozen post-failure
timestamp either, so the game did not run and quietly fail to log — it did
not run at all. Whether the board would not boot or was not started cannot be
settled from its own logs (see the clock finding in the [hardware repository](https://github.com/mkadie/Uno-Q-Eye-Tracking/blob/master/RESULTS.md)). **A third of the
exhibition produced no data and nothing on the rig said so at the time.**

**All 136 sessions used `cal_points = 9`** — the short grid plus the linear
model, in the field, all weekend. That is the configuration the schedule
assumed and it held.

| | |
|---|---|
| sessions / throws | **137 / 2732** |
| valid after auto-flags | 1478 (**54%**) |
| accuracy p50 / p95 | **6.26 deg / 20.60 deg** |
| worst | 49.16 deg |
| bias | -6.3, 2.7 px |
| scatter about the bias | x 88 px, y 62 px |
| seating p50 | 495 mm (p5-p95 394-637) |

**6.26 deg is the honest headline, not 3.27.** One practised subject who knows
to hold still is not the population, and the gap between those two numbers is
the size of that difference.

**Accuracy decays with movement away from the calibration distance.** Stayed
put (|d| <= 18 mm): 5.30 deg (n=735). Moved: 8.93 deg (n=736). **Half of all
visitors moved.** Recalibrate on a shift; do not read this decay as tracker
noise.

**The error is bias/drift-dominated, not jitter.** Per-throw fixation scatter
24 px p50 against an error scatter of 88 x 62 px -- ratio **0.22**. Averaging
over a dwell will NOT rescue it. The gain has to come from calibration, not
filtering, which is the opposite of what the steadiness result suggests alone.

**The auto-flags dropped 43% of throws and moved p50 by only -0.46 deg.** A
filter eating a third of the data while barely changing the answer is largely
measuring itself. `head_turned` 538, `face_lost` 511, `head_pitched` 348,
`bad_distance` 302. Median error of EXCLUDED throws was 7.08 vs 6.26 kept --
close enough that the flags are not separating good from bad very sharply.
Read the counts as a description of a faire crowd, not of the tracker.

**One row has dist_mm = -509.5 and is NOT flagged.** A physically impossible
seating distance reached the summary. One row in 1964 changes nothing, but a
guard that misses a *negative* distance will miss a merely wrong one, and
those do not announce themselves.

## Per visitor — the number that decides whether this is demoable

From the 124 session summaries (13 sessions ended with no summary at all):

| | |
|---|---|
| throws per visitor | p50 **12**, p95 58, max 148 |
| session median error | p50 **5.78°**, IQR 4.48–7.02, worst 33.74° |
| visitors with median ≤ 5° | 41 / 111 (**36%**) |
| visitors with median ≤ 7° | 83 / 111 (**74%**) |
| visitors with median ≤ 10° | 97 / 111 (**87%**) |
| **visitors with ZERO valid throws** | **13 (10%)** |

**One visitor in ten got nothing at all.** That is the number to quote, not
the 6.26° pooled median — a pooled average over throws is dominated by the
visitors who stayed longest, and it cannot show you the person who sat down,
got no tracking, and left. 87% at 10° or better with a 10% total-failure rate
is a fair one-line summary of the weekend.

**Saturday by hour shows no fatigue trend and no lighting trend** — valid rate
swung 13%–78% and p50 3.58°–13.31° hour to hour with no ordering. The 22:00
hour is the odd one: 78% valid (the best) at 13.31° p50 (the worst), which is
a calibration that held its lock while pointing somewhere wrong. Per-hour
variation is dominated by *who* sat down, not by the time of day.

**The log was crash-damaged and nearly unreadable.** Line 1633 came back with
234 NUL bytes spliced in front of it -- ext4 had allocated the block but the
write never landed. `json.loads` died on it and took all 137 sessions with
it. Stripping the NULs recovers the line intact, so nothing was lost, but
`analyse_study.load()` now skips unparsable lines and **prints the count**.

## What separated the visitors who got nothing: HEAD TURN, and it is a cliff

14 of 136 sessions (10%) produced not one valid throw. Four hypotheses were
put to the data; **one dominates and one is refuted.**

**Head turn is a cliff at ~20°, not a slope.** Across all 2594 throws:

| \|head turn\| | throws | valid | p50 err |
|---|---|---|---|
| 0–5° | 955 | **78%** | 5.69° |
| 5–10° | 532 | 71% | 6.22° |
| 10–15° | 313 | 58% | 7.08° |
| 15–20° | 199 | 63% | 10.41° |
| **20°+** | 591 | **5%** | 12.84° |

Pitch behaves the same way: 72% valid below 5°, **4% beyond 20°**. Past about
20° the tracker does not degrade, it stops — which is exactly the operator's
read at the booth, that the camera could only see one eye.

**Every one of the 14 failed sessions sat beyond that line.** Median
\|turn\| was ≥ 11.8° in all 14 and ≥ 25° in 10 of them, against 1.9° for
sessions that worked. `head_turned` fired on 71% of their throws and
`head_pitched` on 60%, versus 16% and 9%. Face detection ran at 0.75 against
1.00, and in four sessions the face was **never detected at all**.

**Distance is REFUTED as the differentiator.** The failed sessions' median
\|dist − cal\| was **0.0 mm** — they did not move — against 7.1 mm for the
sessions that worked. They sat at 543 mm vs 514 mm, both inside the band.
Only 3 of 14 sat outside 500–650 (736, 606, 361 mm) carrying `bad_distance`.
Distance costs accuracy once tracking works (5.30° vs 8.93°, above); it is
not what makes tracking fail outright.

**"Clicked and walked away" is real but small: 4 of 14** threw twice or fewer.
One threw once with a median pitch of 135° — looking somewhere else entirely.

**Three of the 14 stayed and kept trying** — 53, 55 and 28 throws — and never
got a single valid one, at \|turn\| of 32°, 60° and 46°. Those three are the
honest product failure. They wanted it to work, and nothing on screen told
them their head was the problem.

**The fix is already computable.** `head_turn_deg` is measured per frame and
is what the flag fires on. Nothing showed it to the player. A cue at 15° —
"turn to face me" — would have recovered most of this 10%, and costs no new
measurement.

## The steadiest visitor beat every lab run

| | this visitor | faire median | developer best |
|---|---|---|---|
| median error | **2.11°** | 6.26° | 3.27° |
| p95 | **5.30°** | 20.60° | 5.56° |
| fixation scatter | **12.0 px** | 24 px | 15.0 px |

A companion held the visitor's head still during set-up and play. The steadiness shows in the scatter rather than in the
pose, which is what holding a head produces: a fixed offset, not a moving one. It suggests that the hardware can do about
this well when the head keeps still, and that most of what the others lost was posture, not the camera.

# Squeeze First

*Status: **proposed**. Draft 0.1, 2026-12-25. Nothing has been recorded.*

**In one sentence:** before playing the T-Rex Rubber Chicken Challenge (TRuCC), a player squeezes the rubber chicken for
10 to 30 seconds; the device sets itself up for them, and, **if they agree**, the squeezes are kept, so that the next
person's device can be set up faster.

## The question

1. Can half a minute of squeezing set a device up as well as a person adjusting it by hand?
2. Do people fall into a few **starting groups**, such as "light and quick" or "strong and slow to let go"? If so, a new
   device could begin close to right.
3. For someone who does it again, week after week: can we follow how their ability changes?

This is the first calibration of the [adaptive option](https://github.com/mkadie/Standards-For-Assistive-Devices/pull/15).

## What a player does

About 25 seconds. The device leads with sound and picture.

| seconds | it says | it learns |
|---|---|---|
| 0 to 4 | "Just hold the chicken" | weight at rest, shaking |
| 4 to 12 | "Squeeze gently, five times" | a normal press: how hard, how alike |
| 12 to 16 | "Now as hard as is comfortable, twice" | the range |
| 16 to 21 | "Squeeze and hold ... and let go" | holding, and how fast they let go |
| 21 to 25 | "As fast as you like!" | speed |

Then the game starts, already set up. Anyone may stop early and play with ordinary settings. "As hard as is
comfortable", never "as hard as you can".

**Recording is a separate question, asked first**, before the first squeeze:

> *We are learning how different people squeeze, to make better devices for people who cannot use a keyboard. May we keep
> your squeezes? Only pressure and time: no name, no picture. You can say no and play just the same.*

No, or no answer: used for the game, then forgotten. **Until a review allows it, the question is not asked and nothing is
kept.**

## What is recorded

| item | why |
|---|---|
| pressure, 50 times a second, and the step it belongs to | everything else is worked out from this |
| which chicken, and that day's check of it | **no two chickens squeeze alike.** Otherwise we would be studying chickens |
| hand, arm, foot or other | changes everything |
| settings the device chose, and whether the player kept them | question 1 |
| game result | does better set-up mean better play? |
| *asked, may be skipped:* age in tens; "does anything make squeezing hard for you?" | whether groups mean anything |

Not recorded: name, face, voice, exact age, diagnosis, exact time (the day only).

**From each recording:** level and shake at rest, gentle and strong peaks, how alike the presses are, time to rise and to
let go, how the hold fades, presses per second.

## Groups are for settings, not for people

A group is a **set of starting numbers**. It is never a diagnosis, is not shown to the player as a label, and is thrown
away once the device has learned the person. If simple settings do as well as groups, we drop the groups and say so.

## What it cannot show

* **Booth visitors are mostly not the people these devices are for.** The first results will show that the method works and
  what an easy case looks like. **Groups that matter need people who find squeezing hard**, and that is stage 3.
* A squeeze is not a puff. The [Breath Library](../breath-library/README.md) needs its own numbers.
* 100 people give any percentage to within about 10 points either way. Enough to see large groups, not rare ones.

## Where to start

**With rubber chickens at Challenger Memorial** *(the author, 2026-12-25; not yet agreed with them)*. **The first visits are for playing
only: nothing is recorded.** They show whether people enjoy it and whether the chicken works for them. Who comes, their ages, and who may
say yes for them decide what the ethics board must be asked. If people there find squeezing hard, this is closer to stage 3 than to stage 2,
and that is the more useful study.

The plan is [up for discussion in mid-January 2027](https://github.com/mkadie/SipNPuff/pull/8), in the Sip-N-Puff repository.

## Stages

| | who | how many | what it settles |
|---|---|---|---|
| **1** | ourselves | 5, ten times each | does one person look like themselves twice? Do two chickens agree? If not, stop and fix |
| **2** | adult booth visitors who agree | 100 | does it take under 30 seconds, and set the game up well? |
| **3** | adults with limited movement, with a clinical partner | 10 to 20, several visits | the real question; each person described separately |
| **4** | the same people, at home | 5 to 10, weekly for 3 months | change over time |

**Following someone over time needs a code that links their visits.** That is more private than stage 2, and needs its own
consent, asked again now and then.

**A fair test of question 1:** half start with learned settings and half with the shipped ones, by lot. Count missed and
accidental presses in the game.

## Every morning, test the chicken

Squeeze each chicken with the same weight, five times, and write down the pressure. Replace it if it has moved by more than
10% *(proposed)*. Note the room's temperature: a warm chicken reads higher.

## Risks

| risk | what we do |
|---|---|
| **Latex** | only chickens known to be free of natural latex. A sign, too |
| Germs from hand to hand | a wipeable cover, cleaned between players; hand gel |
| Pain or strain | "comfortable"; stop any time |
| Someone learns that they are weak or shaky | show no score for the squeezes, and compare them with nobody |
| Children at the booth | they play; **nothing is kept** |
| A pattern that points to a person | the day, not the time; no small groups in public |

## Hardware and cost

| | |
|---|---|
| [Sip-N-Puff](https://github.com/mkadie/SipNPuff) | $21 to $45 in parts (its own estimate) |
| Rubber chicken, latex-free, and tube | about $10 *(guess)* |
| T-Rex Talker running TRuCC | already built |

| for stage 2, 100 people | estimate |
|---|---|
| two sets, so that one can fail | $60 to $110 |
| covers, wipes, spare chickens, printed sheets | about $50 |
| people: two, for two days at a fair, and preparation | about 40 hours |
| ethics review | **not known: ask** |

## Changes needed in the programs

1. TRuCC: the guided squeeze before the start screen. *(TRuCC is a private repository for now.)*
2. Sip-N-Puff: the adaptive option, and sending raw pressure 50 times a second.
3. A recorder that **cannot** keep anything unless "yes" was given.

## What must happen before it starts

- [ ] stage 1, on ourselves
- [ ] what the chickens are made of
- [ ] someone who has trouble squeezing has tried it and told us what is wrong with it
- [ ] an ethics board has been asked
- [ ] the consent words tested: can a visitor say back what they agreed to?

## History

* 2026-12-25, later: Challenger Memorial proposed as the first place, starting with play.
* 2026-12-25: first draft. The author's idea: 10 to 30 seconds of squeezing before TRuCC, opt-in, to find classes of users,
  speed up first set-up, and track ability over time.

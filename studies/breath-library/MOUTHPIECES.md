# Mouthpieces without the waste

*An investigation for the [Breath Library](README.md), 2026-12-25. Reading and arithmetic only: nothing here has been built or
tested. An infection-control professional has not read it, and must before anyone puts a recycled part in their mouth.*

> **Decided by the author, 2026-12-25: the mouthpiece is a souvenir.** Each visitor keeps theirs, shaped like a chicken or a pig (*"I kissed a
> pig and made it talk"*). Nobody recycles or moulds anything at the exhibit. The first [test design](https://github.com/mkadie/LowCostAirIsolator/pull/3) moves the membrane into the
> mouthpiece, as suggested below, and costs about $0.65 each. What follows is the investigation that led there.

## The idea

After a visitor has tried breath control, the membrane is thrown away, and the mouthpiece is chopped, melted and moulded into a new
one while they watch, like the souvenir machines at The Henry Ford museum. The rest goes into a basket for cleaning.

## In short

1. **It can be done on a table**, and it would make a very good exhibit.
2. **The melt is probably hot enough. "Probably" is not good enough for a mouth**, and nobody whose work we found has shown it.
3. **The weak point is the chopper, not the heat.** So change the order: **clean and sterilise first, chop afterwards.**
4. **Start with something nobody puts in their mouth.** *Your mouthpiece becomes a chicken.* The show is the same, and the hard
   question can wait for proof.
5. **Less plastic beats recycled plastic.** One small change to the isolator cuts it about five times.

## First, use less: move the membrane forward

Today the membrane sits between the two halves of the isolator. Breath goes through the mouthpiece *and* the front half, so
both belong to one person.

```
 now:       [mouthpiece]──[front half]──membrane──[back half]──sensor
             └──── breath: 1 person ──┘            └── clean ──┘

 proposed:  [mouthpiece + membrane]──[holder]──sensor
             └── breath: 1 person ─┘  └ clean ┘
```

If the membrane is held **inside the mouthpiece**, only that one small piece meets breath. The holder is touched by hands,
not mouths: **that is the part for the basket**, wiped or washed between people. If a membrane is found broken, the holder is
treated as used too.

| for 100 people | plastic |
|---|---|
| a whole printed isolator each (26 g) | 2.6 kg |
| only a small moulded mouthpiece each (about 5 g, *a guess*) | 0.5 kg |

It should snap together with **no screws and no glue**, so that the membrane comes off in one pull. Nitrile and metal must not reach the
melt.

## Does melting sterilise?

| | |
|---|---|
| What is proven | dry heat: 170 °C for 60 minutes, or 160 °C for 120 ([CDC](https://www.cdc.gov/infection-control/hcp/disinfection-sterilization/other-sterilization-methods.html)) |
| What moulding does | polypropylene at roughly 200 to 230 °C for some minutes |
| By the usual rule of thumb (each 20 °C more needs a tenth of the time) | at 210 °C, about 36 seconds does what an hour does at 170 °C |
| **So** | the heat is likely plenty, *if every bit of plastic gets that hot*. Plastic heats slowly, and a cold lump in the middle does not |

**What the heat does not fix:**

* **Dirt.** Dead is not clean. CDC says that things must be [cleaned before they are
  sterilised](https://www.cdc.gov/infection-control/hcp/disinfection-sterilization/cleaning.html), because dirt protects what is
  under it. Dried saliva would also be baked into the new mouthpiece.
* **The chopper.** Chopping used mouthpieces first spreads what is on them over the blades, the bin, the air and the
  operator. Everything after it is then suspect.
* **Proof.** We searched for a study showing that moulding by itself kills germs in medical plastic, and did not find one. The
  recycling work we did find disinfects *before* it melts.

## The order that works

| | step | note |
|---|---|---|
| 1 | visitor pulls out the membrane and drops it in the bin | nitrile, a fraction of a gram |
| 2 | mouthpiece into a closed box | nobody handles it bare-handed |
| 3 | **wash** | |
| 4 | **steam under pressure, 121 °C, 20 minutes** | an ordinary laboratory method. Polypropylene stands it: a [2026 study](https://pubs.rsc.org/en/content/articlelanding/2026/su/d6su00069j) found no harm to laboratory polypropylene |
| 5 | dry, and **now** chop | the chopper stays clean |
| 6 | melt and mould | |
| 7 | check, bag | |

Steps 3 to 5 take hours. So **what the visitor drops in is not what comes out of the machine a minute later.** Say so on the sign: "Today
we are moulding last week's". Polypropylene, not the printer's PLA or PETG: those soften in the steam.

## Three loops, easiest first

| | what is made | mouth? | what it needs |
|---|---|---|---|
| **1. Your mouthpiece becomes a chicken** | a small chicken to take home, from used, treated mouthpieces | **no** | the order above, a safe machine, a chicken mould |
| **2. New ones, made in front of you** | mouthpieces from *new* food-grade pellets | yes | the machine kept only for this, clean hands, a check of the finished part |
| **3. The full circle** | mouthpieces from used mouthpieces | **yes** | proof, below |

Loops 1 and 2 together already tell the whole story, and need two machines or two barrels: **used and new plastic never share one.**

**What loop 3 needs:**

* test strips with heat-resistant spores through the whole process, several times, by a laboratory
* tests of what comes out of recycled plastic into saliva. For food, the [FDA](https://www.fda.gov/food/packaging-food-contact-substances-fcs/recycled-plastics-food-packaging)
  worries about contaminants that stay in, and looks at each process case by case. Ours has one advantage: we know what goes in
* a limit on the number of rounds. Polypropylene weakens each time it is melted. Mixing in new pellets helps
* an answer on whether this counts as reprocessing a medical device. We could not find the FDA's page on that; **ask**
* the ethics board's yes, and telling the visitor plainly: "this was made from used ones"

## The show

[The Henry Ford](https://www.thehenryford.org/explore/blog/molding-the-future-with-mold-a-ramas/) has ten Mold-A-Rama machines from the
1960s, which make a plastic figure in under a minute behind a window. *(Mold-A-Rama is somebody's brand: take the idea, not the name.)*

| station | the visitor |
|---|---|
| 1. Breathe | plays with breath control |
| 2. Take apart | pulls off the membrane, drops the mouthpiece in the clear box: "in here: 214 this month" |
| 3. Watch | the next chicken is pressed, behind a screen |
| 4. Take home | a chicken still warm from the mould, made of someone's mouthpiece |

Pulling the handle would be the best part, and is an operator's job: **melted plastic at over 200 °C sticks to skin.** A visitor's
big button, or a *pillow key*, can start a press that a trained person has armed. That also shows an assistive switch
doing real work.

**Safety:** a screen between people and the hot parts; the chopper not at the exhibit at all; moving air; polypropylene
only, never PVC, whose fumes are poisonous; a fire extinguisher; a word with the venue and its insurer first.

## Cost

| | about |
|---|---|
| small hand-worked moulding machine | [€450](https://bazar.preciousplastic.com/machines/injection/injection-fully-built/precious-plastic-injection-machine-manual-operation-plastic-injection/) (Precious Plastic, 400 W); others $1,200 to $2,200 |
| moulds: one chicken, one mouthpiece | not known. A cut aluminium mould may cost more than the machine; ask a makerspace |
| pressure steriliser | not known. **A kitchen pressure cooker is not a proven one**; a school, dentist or laboratory may help |
| plastic | small change |

At 100 visitors in an eight-hour day the machine must make one piece every five minutes. That is easy.

## Is it really greener?

**A little. Mostly it is a story that people remember.** Melting 100 mouthpieces takes under 0.1 kWh, but a 400 W machine kept hot all day
uses about 3 kWh, and the steam more. Set that against half a kilogram of plastic.

| for 100 people | plastic | cost of mouthpieces | good | less good |
|---|---|---|---|---|
| **They take it home and use it again themselves** | 0.5 kg, not thrown away | low | the greenest: used more than once, by one person | only if they have a use for it |
| **Paper mouthpieces**, as for breathing tests | almost none | [$14](https://www.zoro.com/fabrication-enterprises-12-1712-additional-mouthpieces-for-buhl-spirometer-disposable-cardboard-500-piece-12-1712/i/G203928160/) to $86 | simple, sold today | goes soft in 30 minutes? does it hold a sip? is it coated? The shops do not say that they compost |
| **Steel or silicone, steamed between people** | none | higher once, then little | nothing thrown away; made for steam | needs a proven steriliser and records; 100 people need many |
| **Moulded, then recycled into chickens** | 0.5 kg, becomes something | low after the machine | the best show | the most work |
| Whole printed isolator each | 2.6 kg | $210 | works today | five times the plastic |

## Suggested next steps

1. Redesign: membrane inside the mouthpiece, snap fit, no screws. **Useful whatever else is decided.**
2. Try a box of paper mouthpieces on ourselves: do they hold a sip after 5 and 30 minutes?
3. Visit a makerspace with a small moulding machine and press one polypropylene chicken.
4. Show this page to an infection-control nurse, before spending on moulds.

## Sources

Opened 2026-12-25. CDC (two pages) and FDA recycled plastics: read. **Read only as search summaries:** the polypropylene study, The Henry Ford,
the machine and paper prices. The rule of thumb for heat, moulding temperatures and the warnings about PVC and burns are general
knowledge.

## History

* 2026-12-25, later: the author chose the take-home souvenir and dropped the moulding show. A chicken and a pig were designed.
* 2026-12-25: first draft. The author's idea: recycle the mouthpiece on a small injection moulding machine as part of an interactive
  exhibit, membrane thrown away, the rest in a basket for cleaning. The order was changed (sterilise before chopping) and a
  first loop without mouth contact added, for the author to review.

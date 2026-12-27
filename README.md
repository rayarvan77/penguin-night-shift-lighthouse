# The Penguin on the Night Shift at the Tiny Lighthouse

![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e.svg)
![Rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e/rayarvan77/penguin-night-shift-lighthouse/rank.svg)
![Reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-penguin-on-the-1cee052e/rayarvan77/penguin-night-shift-lighthouse/reward.svg)

An entry for the one-image bounty on [make.fun](https://make.fun):
a penguin working the night shift alone at a tiny lighthouse,
keeping the lamp lit for sleepy boats.

## The picture

Night, a rocky islet, and the smallest lighthouse keeper on duty.
The penguin wears a knitted red scarf and a nightcap, polishes the
great lamp lens with one flipper, and holds a steaming mug of cocoa
in the other — eyes half closed, bravely staying awake. The warm
golden beam sweeps down to three little sailboats whose sails have
sleepy closed eyes; they drift home through the light like drowsy
children being tucked in. A crescent moon keeps watch over all of
it.

No caption: the story — one small keeper, awake so everyone else
can sleep — reads in a single glance, even at thumbnail size.

## How it was made

Concept first, generation second. Three angles were weighed: the
penguin asleep on duty with the lamp dimming, the penguin rowing
out to the boats, and the penguin polishing the lens with cocoa in
flipper. The third won because it is funny and warm at once: the
effort of staying awake is the joke, and the sleepy boats are the
reason. The image was generated from a written scene description
built on that contrast — golden lamplight against a deep blue
night, red scarf as the one bright accent.

## Running it

`main.py` (Python 3, standard library only) verifies that the
committed `entry.jpg` is a JPEG of exactly 1024x1024 pixels and at
most 1 MiB, then copies it to `/output/entry.png`, where the
competition harness reads it. No network, no randomness: the same
bytes come out on every run.

```sh
python3 main.py
```

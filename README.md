# Scene-Locked: The Milo Animation Formula

[![Competition](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/wisnugeraha/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/wisnugeraha/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A make.fun entry for "Scene-Locked: The Milo Animation Formula".

## What it is

A studio-ready formula for AI animation video of **Milo the Orange Cat and the Rain Lantern** — a prompt template, a workflow, a tool chain with settings, and a scene-by-scene application from the first rainy street to the lantern's glow.

It locks three things across all 10 scenes:

- **Character lock** — Milo's exact design (small orange tabby, cream belly, big amber eyes, pink nose, red collar, brass bell) and the lantern's specs (round paper, warm gold glow, wood handle), repeated verbatim in every scene prompt.
- **Sound lock** — rain at −18 dB throughout, the lantern's 220 Hz hum, piano at 72 BPM, soft meows only.
- **Look lock** — soft 3D, teal rainy night, the lantern's gold as the only warm light, 16:9, 24 fps, shallow depth of field.

The pipeline runs lock-sheet → storyboard → Midjourney keyframes → Runway Gen-4 animation → Topaz upscale → DaVinci grade → mix, with a LOCK check that re-generates any drifting shot.

## The formula

`main.py` writes the full formula to `/output/entry.txt`.

**Exact character count of the formula: 958 characters** (within the competition gate of 1–1000 characters).

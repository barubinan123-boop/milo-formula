# Scene-Locked: The Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/barubinan123-boop/milo-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/barubinan123-boop/milo-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A make.fun bounty entry: LANTERNLOCK, a scene-by-scene formula for AI
animation video of Milo the Orange Cat and the Rain Lantern — one
character lock, one sound lock, one quality lock, a 7-step workflow,
and three 5-second scenes (15 seconds total) a stranger can run
without asking a question.

The entry text (999 characters):

> LANTERNLOCK: Milo, ginger tabby, 3 white paws, torn left ear, green
> eyes, 2:3 body, amber lantern. TEMPLATE: "[MILO] [ACTION], rain
> -20dB, lantern hum 110Hz, 24fps, 9:16, seed 90210, ref Milo_v1.png".
> WORKFLOW: 1 Kling 2.1 6-view sheet, freeze seed+ref; 2 Kling S1 5s +
> S2 5s + S3 5s = 15s; 3 ElevenLabs "Warm Meow" 170Hz; 4 mix rain -20dB
> / piano 60BPM A-minor / meow -12dB; 5 DaVinci Resolve cut +
> colour-match + 1 LUT; 6 Topaz upscale 1080x1920; 7 lock-check 3/3 or
> redo scene. LOCKS: CHARACTER "[MILO]" verbatim every scene; SOUND
> rain -20dB + hum 110Hz never muted; QUALITY teal-amber grade, 24fps,
> 9:16. SCENES: S1 5s Milo, ginger tabby, 3 white paws, torn left ear,
> green eyes, 2:3 body, amber lantern walks alone in drizzle, lantern
> dark; S2 5s Milo, ginger tabby, 3 white paws, torn left ear, green
> eyes, 2:3 body, amber lantern finds the lantern, glow wakes; S3 5s
> Milo, ginger tabby, 3 white paws, torn left ear, green eyes, 2:3
> body, amber lantern carries lit lantern home, rain softens.

Five candidate formulas were drafted and scored in
[CANDIDATES.md](../CANDIDATES.md); LANTERNLOCK is the best of them.

## Run it

```sh
python3 main.py
```

This writes the formula to `/output/entry.txt` (UTF-8, 999 characters,
no trailing newline) and prints its character count.

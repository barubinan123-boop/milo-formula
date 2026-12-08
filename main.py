"""Milo Animation Formula (LANTERNLOCK) — make.fun bounty entry.

Writes the chosen 999-character formula to /output/entry.txt.
Pure Python stdlib, deterministic, no network, no files outside the repo.
"""

import os

ENTRY = (
    'LANTERNLOCK: Milo, ginger tabby, 3 white paws, torn left ear, green eyes, '
    '2:3 body, amber lantern. TEMPLATE: "[MILO] [ACTION], rain -20dB, lantern '
    'hum 110Hz, 24fps, 9:16, seed 90210, ref Milo_v1.png". WORKFLOW: 1 Kling '
    '2.1 6-view sheet, freeze seed+ref; 2 Kling S1 5s + S2 5s + S3 5s = 15s; '
    '3 ElevenLabs "Warm Meow" 170Hz; 4 mix rain -20dB / piano 60BPM A-minor / '
    'meow -12dB; 5 DaVinci Resolve cut + colour-match + 1 LUT; 6 Topaz upscale '
    '1080x1920; 7 lock-check 3/3 or redo scene. LOCKS: CHARACTER "[MILO]" '
    'verbatim every scene; SOUND rain -20dB + hum 110Hz never muted; QUALITY '
    'teal-amber grade, 24fps, 9:16. SCENES: S1 5s Milo, ginger tabby, 3 white '
    'paws, torn left ear, green eyes, 2:3 body, amber lantern walks alone in '
    'drizzle, lantern dark; S2 5s Milo, ginger tabby, 3 white paws, torn left '
    'ear, green eyes, 2:3 body, amber lantern finds the lantern, glow wakes; '
    'S3 5s Milo, ginger tabby, 3 white paws, torn left ear, green eyes, 2:3 '
    'body, amber lantern carries lit lantern home, rain softens.'
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote /output/entry.txt (%d characters)" % len(ENTRY))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality.

Writes one compact, repeatable AI-animation formula (1-1000 chars UTF-8)
to /output/entry.txt and prints it to stdout. Python 3.13 stdlib only,
no network, fully deterministic: two runs produce byte-identical output.
"""

import os

ENTRY = (
    "FORMULA: LOCK-3. "
    "1) PROMPT: '[CHAR] in [PLACE], [ACTION], [LIGHT], Pixar-style 3D, 9:16, 24fps, seed 4242.' "
    "2) CHARACTER LOCK: Milo -- small orange tabby, big green eyes, blue knitted scarf; "
    "sheet + ref image pinned every scene; seed 4242 fixed. "
    "3) SOUND LOCK: Milo's meow = warm voice 'Willow'; rain = soft loop; "
    "piano = gentle 60bpm; same mix every scene. "
    "4) QUALITY LOCK: 1080x1920, 24fps, Pixar 3D, soft warm light, motion blur 0.5, no shake. "
    "WORKFLOW: script->storyboard->gen scene->lock check->sound->export. "
    "TOOLS: Midjourney (ref), Runway Gen-4 (video), ElevenLabs Willow (voice), CapCut (edit). "
    "S1: Milo walks in gentle rain, lantern unlit, scarf fluttering. "
    "S2: lantern glows warm gold, rain turns to sparkles. "
    "S3: Milo shares light with friends under one big umbrella. "
    "CARRY: never retype Milo -- reuse the same sheet, seed 4242, voice 'Willow' "
    "and warm palette; if frame 1 of a scene breaks the sheet, regenerate it, never patch it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()

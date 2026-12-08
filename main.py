#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula text to /output/entry.txt (UTF-8, 1-1000 chars).
Run: python3 main.py [/output/entry.txt]
"""
import os
import sys

FORMULA = (
    "SCENE-LOCK: paste [CAT][SEED][LOOK][SOUND] verbatim into every scene "
    "prompt; change only [ACTION]. [CAT] small orange tabby, amber eyes, "
    "cream belly, faded red scarf, 3/4 view, eye level. [SEED] 7701 + same "
    "ref frame. [LOOK] teal-blue rainy night, warm gold lantern light, soft "
    "grain, 24fps, 16:9, slow push-in, eye-level tracking. [SOUND] rain loop "
    "-18dB, lantern hum 220Hz -24dB, piano 60bpm, same mix every cut. CHAIN: "
    "Midjourney sheet --cref, Kling 2.1 img2video 5s/scene, creativity 0.3, "
    "camera fixed, last frame seeds next first frame, ElevenLabs voice "
    "Milo-warm, CapCut 24fps. LIGHT: cold blue rules scene 1, gold takes "
    "over by scene 3, dawn balances both in scene 5. SCENES: 1 rainy street, "
    "Milo shelters, lantern dark. 2 paw touches lantern, first flicker. 3 "
    "gold light spreads, rain turns to sparkles. 4 Milo shares light under "
    "one umbrella. 5 dawn, lantern glows, Milo asleep beside it. QC: wrong "
    "eyes, scarf or seed = regenerate; never change seed, ref, voice or tempo."
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    if not 1 <= len(FORMULA) <= 1000 or not FORMULA.strip():
        raise SystemExit("gate: formula must be 1-1000 non-blank chars, "
                         f"got {len(FORMULA)}")
    with open(out, "wb") as f:
        f.write(FORMULA.encode("utf-8"))


if __name__ == "__main__":
    main()

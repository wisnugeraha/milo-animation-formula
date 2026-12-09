"""Scene-Locked: The Milo Animation Formula.

A studio-ready formula for AI animation video of Milo the Orange Cat
and the Rain Lantern: character lock, sound lock, look, prompt template,
workflow with tool chain and settings, and a scene-by-scene application.
Writes the formula to /output/entry.txt (fallback: ./entry.txt).
"""

ENTRY = """MILO FORMULA: SCENE-LOCKED
LOCK (in every scene): Milo, small orange tabby, cream belly, big amber eyes, pink nose, red collar, brass bell. Lantern: round paper, warm gold glow, wood handle. Same design always.
LOOK: soft 3D, teal rainy night, gold lantern = only warm light, 16:9, 24fps, shallow DOF.
SOUND: rain -18dB always; lantern hum 220Hz -30dB; piano 72BPM; soft meows only.
TEMPLATE: LOCK + action + camera + light + sound + 'rain, lantern glow, cinematic'.
PIPELINE: lock-sheet, storyboard, keyframes (Midjourney --ar 16:9) > animate (Runway Gen-4, motion 5, fixed cam) > Topaz > DaVinci grade > mix, LOCK check, re-gen drift.
S1 rainy street, Milo under awning, wide. S2 lantern in puddle, close-up, glow. S3 lifts it, low angle. S4 alley walk, tracking. S5 stray dog, two-shot. S6 shares light, close-up. S7 storm peak, high angle. S8 lantern flickers, Milo shields it. S9 rain stops, dawn gold, wide. S10 lantern on door, Milo sleeps, pull-back."""

if __name__ == "__main__":
    import os

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        out_path = "entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)
    print(ENTRY)

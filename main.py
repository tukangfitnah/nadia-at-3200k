#!/usr/bin/env python3
"""Write the reusable same-face image formula to the harness output path.

One named character, one style and one light are locked verbatim; only the
bracketed scene, pose, wardrobe and camera slots may change between runs.
"""

import os

# Nadia stays Nadia: locks are pasted, slots are the only moving parts.
ENTRY = (
    "FACE (verbatim, never reword): Nadia Voss, 34, oval face, wide-set "
    "grey-green eyes, left brow 2mm higher, straight nose, thin lips, "
    "mole 1cm below right mouth corner, chin-length black bob, centre "
    "part, straight hairline, pores, no filter.\n"
    "STYLE+LIGHT: matte gouache, ink outline, paper grain, palette "
    "#F2E3C9/#B5522D/#274156/#7A8B5A only, warm 3200K key 45° left, cool "
    "rim+soft shadow right, low contrast.\n"
    "TEMPLATE: [FACE]+[STYLE+LIGHT], [SCENE=rainy tram stop], "
    "[POSE=standing, hands visible], [WARDROBE=rust coat], "
    "[CAMERA=85mm eye-level waist-up]; slots only; same seed+face ref; "
    "negative: other/younger woman, extra fingers, text.\n"
    "SCENES (same Nadia): tram/#B5522D coat/wet ticket; market/#7A8B5A "
    "scarf/oranges; library ladder/#274156 cardigan/#B5522D book. Same "
    "face/bob/mole/palette/key in all.\n"
    "CHECK, any NO=fail, reroll slots only: mole, raised left brow, eye "
    "shape/spacing match? bob/hairline same? key left, cool rim+shadow "
    "right? only 4 colours, grain not noise? 5 fingers/hand, no text?"
)


def main() -> None:
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()

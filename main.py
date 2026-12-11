#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short DIY recipe recreating the Baccarat Rouge 540 scent at
home from its public notes to /output/entry.txt.
Gate: UTF-8 text, 1-1000 chars, not whitespace-only.

Chosen recipe: sectioned (You need / Blend / Macerate / Dilute / Wear) so
a first-time blender can follow it without guesswork. All nine public
notes are named twice — once in the materials list, once in the blend with
their top / heart / base roles labelled — so the recipe reads as faithful
to the scent. The concentrate is 100 drops in all (6+12+14+8+8+12+6+10+4
aromatics + 20 jojoba), diluted 2 ml + 8 ml perfumer's alcohol to a 20%
EDP; the 4-week maceration suits the amberwood / ambroxan spine, and the
finish covers how much to apply, storage, shelf life and how to tell the
blend has settled. An original inspired-by blend in my own proportions,
not the commercial formula.
"""
import os

RECIPE = (
    "Baccarat Rouge 540 at home — an inspired-by blend (10 ml EDP)\n"
    "\n"
    "You need: saffron and jasmine absolutes, amberwood oil, ambergris "
    "accord, fir balsam, cedarwood, sugar-cane absolute, ambroxan 10%, "
    "oakmoss absolute, jojoba oil, perfumer's alcohol, a 10 ml dark-glass "
    "bottle — all from a perfumery supplier.\n"
    "\n"
    "Blend the concentrate (100 drops total; top: saffron, jasmine; heart: "
    "amberwood, ambergris; base: the rest): saffron 6, jasmine 12, "
    "amberwood 14, ambergris 8, fir balsam 8, cedarwood 12, sugar cane 6, "
    "ambroxan 10, oakmoss 4, jojoba 20. Stir, cap, rest overnight.\n"
    "\n"
    "Macerate 4 weeks cool and dark, shaking once a week — the amberwood "
    "and ambroxan need the time to round out.\n"
    "\n"
    "Dilute: 2 ml concentrate + 8 ml perfumer's alcohol (20%, EDP "
    "strength). Rest 48 hours.\n"
    "\n"
    "Wear: 1–2 sprays on pulse points; saffron bright on top, amber and "
    "balsam underneath. Store in the dark; keeps 12 months. It has settled "
    "when the alcohol edge is gone and the scent smells the same two days "
    "running."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be blank"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

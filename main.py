#!/usr/bin/env python3
"""Kitchen Perfumery entry: an inspired-by Libre recipe, one 30g bottle.

Original interpretation of the public notes only; ambroxan stands in
for ambergris so a beginner can actually make this at home.
"""

import os

ENTRY = """Libre Kitchen No. 9 - one 30g bottle

Top: lavender oil 0.6g, mandarin oil 0.8g, blackcurrant bud absolute 0.2g, petitgrain oil 0.4g.
Heart: lavender absolute 0.5g, orange blossom absolute 0.6g, jasmine absolute 0.4g.
Base: white musk oil 0.7g, vanilla extract 0.5g, cedarwood oil 0.3g, ambroxan 0.1g (ambergris stand-in).
Plus perfumer's alcohol 24.9g.

Stir the oils into the alcohol in a clean jar, like whisking vinaigrette, then funnel into a spray bottle and label the date. Rest it dark for 14 days, shaking daily; the scent softens from sharp lavender to warm vanilla-musk. Patch-test a drop inside your elbow for 24 hours; stop if it itches or burns."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

"""Sauvage at Home: one DIY recipe that rebuilds the Dior Sauvage scent
from its public notes. Run it and it writes the recipe to entry.txt."""

import os

ENTRY = """Sauvage at Home — an inspired-by eau de toilette, 30 ml at 15%.

Concentrate (4.5 ml): bergamot 24 drops, Sichuan pepper 6 drops, lavender 12 drops, star anise 3 drops, ambroxan 4 drops (10% dilution), vanilla absolute 6 drops. Add in that order — bright top first, warm base last — into a 10 ml amber bottle, swirling gently after each oil.

Macerate: cap and rest 4 weeks in a cool, dark cupboard, swirling once a week. Dilute: pour in 25.5 ml perfumer's alcohol, shake, rest 48 hours, chill 24 hours, then filter into a 30 ml spray bottle. That gives 15% fragrance in alcohol.

Safety: patch-test one diluted drop on your inner arm and wait 24 hours. The alcohol is flammable — keep flames away and mix by an open window. Store upright, away from heat and light; use within 12 months."""

def main():
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the local fallback.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

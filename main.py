"""Write one DIY Sauvage-style perfume recipe to /output/entry.txt (or argv[1])."""

import sys
from pathlib import Path

RECIPE = """Sauvage-style DIY (inspired-by, not the original). 10 ml concentrate:
Base: ambroxan 0.5 g (crystals), vanilla absolute 4 drops.
Heart: lavender 12 drops, Sichuan pepper CO2 5 drops, star anise 2 drops.
Top: Calabrian bergamot (bergapten-free) 18 drops.
Perfumer's alcohol to 10 ml.
Mix in a glass beaker: dissolve ambroxan in 3 ml alcohol, stirring until fully clear (~5 min), add vanilla; stir, rest 10 min. Add heart oils; stir, rest 10 min. Add bergamot; top up to 10 ml.
Macerate: sealed, cool and dark, 3 weeks; shake every 3 days.
Dilute: 1.5 ml concentrate + 8.5 ml perfumer's alcohol = 10 ml at 15% (EDT); scale 7.5 + 42.5 ml for 50 ml. Rest 1 more week, then filter.
Safety: patch test on inner forearm 24 h first. Alcohol is flammable: no flames or sparks. Ventilate; wear gloves. Store in sealed amber glass, away from heat, sun and children. Keep oils off broken skin and out of eyes.
"""


def main() -> None:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()

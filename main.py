"""Write the Baccarat Rouge 540 inspired-by home recipe to the entry file.

The competition harness hands the entry a sandbox with /output mounted; a
local run (makefun grade-local --driver process) passes MAKEFUN_OUTPUT_DIR
instead, so both are honoured. The gate caps the text at 1000 characters,
checked here before the file is written so a broken build never ships.
"""

import os
from pathlib import Path

MAX_CHARS = 1000

RECIPE = """Baccarat Rouge 540, DIY, 30 mL EDP
Materials (Perfumer's Apprentice/Pell Wall): ambroxan, Iso E Super, cedramber, cedar, fir balsam absolute, oakmoss absolute, ethyl maltol, hedione, jasmine absolute, saffron absolute, safranal, ambergris tincture.
Dilute in DPG: ambroxan, ethyl maltol 50%; oakmoss, saffron 10%; safranal 1%.
Drops (1 = 0.05 mL): base ambroxan 24, Iso E Super 20, cedramber 12, cedar 8, fir balsam 6, oakmoss 3, ethyl maltol 8; heart hedione 16, ambergris tincture 10, jasmine 6; top saffron 5, safranal 1 = 119 drops, 6 mL.
Stir base 10 min in a 30 mL amber bottle, add heart then top, rest 24 h. Add 24 mL 96% ethanol, cap, macerate 4 weeks dark at 18-22C. Chill 24 h, filter into a sprayer: 20% EDP.
Wear 2 sprays on pulse points; saffron is sharp 20 min, burnt-sugar haze peaks at 2-4 h. Store cool, dark.
Ambroxan and ethyl maltol give burnt-sugar aura, cedramber and cedar shape the amberwood, balsam and oakmoss anchor it, saffron lifts it. Original inspired-by blend.
"""


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    text = RECIPE.strip()
    if not text or len(text) > MAX_CHARS:
        raise SystemExit(f"entry text length {len(text)} outside 1..{MAX_CHARS}")
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote {out / 'entry.txt'} ({len(text) + 1} chars)")


if __name__ == "__main__":
    main()

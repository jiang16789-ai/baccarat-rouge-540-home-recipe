"""Write the Baccarat Rouge 540 inspired-by home recipe to the entry file.

The competition harness hands the entry a sandbox with /output mounted; a
local run (makefun grade-local --driver process) passes MAKEFUN_OUTPUT_DIR
instead, so both are honoured. The gate wants UTF-8 text of 1 to 1000
characters that is not only white space; both halves of that rule are
checked here, before anything is written, so a broken build never ships.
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


def entry_text() -> str:
    """The recipe as the gate reads it: stripped, one trailing newline."""
    return RECIPE.strip() + "\n"


def check_gate(text: str) -> None:
    """Hold the text to the gate's two rules before it is written."""
    if not text.strip():
        raise SystemExit("entry text is only white space")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry text length {len(text)} is over {MAX_CHARS}")


def output_dir() -> Path:
    """The sandbox mounts /output; a local process run names it in the env."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    text = entry_text()
    check_gate(text)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main()

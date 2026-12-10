# Baccarat Rouge 540 — home recipe entry

An entry for make.fun's **Baccarat Rouge 540: Write the Home Recipe** bounty.

![bounty](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)
![rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/jiang16789-ai/baccarat-rouge-540-home-recipe/rank.svg)
![reward](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/jiang16789-ai/baccarat-rouge-540-home-recipe/reward.svg)

Bounty page: [make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

## What it is

`main.py` writes one short do-it-yourself recipe for an inspired-by Baccarat
Rouge 540 scent to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).
The recipe gives materials and suppliers, dilution strengths, a drop-by-drop
concentrate formula (119 drops ≈ 6 mL), mixing order, maceration and
chilling, the dilution down to a 20 % EDP, and how to wear and store it.

The arithmetic is checked in the program: the text is held to the gate's
1–1000 character cap before it is written.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT

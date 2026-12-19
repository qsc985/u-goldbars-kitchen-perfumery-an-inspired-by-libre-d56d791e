[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e) [![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/qsc985/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e) [![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/qsc985/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

# Kitchen Perfumery: An Inspired-by Libre Recipe

A pure-stdlib Python program that writes one short, original DIY perfume recipe (inspired by Libre's public notes, not the proprietary formula) to `entry.txt`. Every ingredient is given in grams for one 10g bottle (2.00g fragrance oils + 8.00g perfumer's alcohol), with simple mixing and maceration steps and a patch-test safety note.

## Recipe

Libre-Inspired Kitchen Perfume (10g)
Original lavender-forward inspired-by blend, not Libre's proprietary formula. Use a 0.01g scale.
Top: mandarin 0.25g, blackcurrant 0.10g, petitgrain 0.15g.
Heart: lavender 0.45g, orange blossom 0.30g, jasmine 0.20g.
Base: musk 0.15g, vanilla 0.25g, cedar 0.10g, ambergris accord 0.05g.
Perfumer's alcohol 8.00g.
Mix: Tare a clean 10ml spray bottle on the scale. Add base, then heart, then top oils one by one; add alcohol last. Cap, shake 30 seconds, label with the date. Macerate in a dark cupboard 14 days, shaking daily, then rest 2 days before wearing.
Safety: Patch-test one spray on your inner elbow and wait 24 hours; do not use if it itches or reddens.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` by default; set `MAKEFUN_OUTPUT_DIR` to write elsewhere:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

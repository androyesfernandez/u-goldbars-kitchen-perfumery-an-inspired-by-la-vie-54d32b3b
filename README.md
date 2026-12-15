# Kitchen Perfumery — La Vie Est Belle-Inspired Spray

[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/androyesfernandez/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/leaderboard)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/androyesfernandez/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

An original kitchen-perfumery recipe inspired by the public note profile of
La Vie Est Belle: a bright pear-and-blackcurrant opening over powdery iris
florals, drying down to praline-vanilla warmth. The batch is 30.00 g at 20%
accords in perfumer's alcohol, built from cosmetic-grade accords, macerated
for four weeks, and finished with a patch-test safety note.

`main.py` holds the entry text and validates it before writing: length
(1–800 characters), all nine required notes present, ingredient gram amounts
summing to 30.00 g with accords at 6.00 g, the patch-test safety line last,
and no trailing newline.

## Run

```bash
python3 main.py
```

This writes `entry.txt` to `/output/` (falling back to `./entry.txt` if
`/output` is not writable). Set `OUTPUT_DIR` to write somewhere else:

```bash
OUTPUT_DIR=/tmp/kitchen-perf-test python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

# Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe

[![Bounty](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a)
[![Rank](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/moraclem/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/leaderboard)
[![Reward](https://make.fun/badge/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/moraclem/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a/leaderboard)

`main.py` writes a single short DIY scented candle recipe to
`/output/entry.txt`. The recipe is an original inspired-by blend built
only from the public Mahogany Teakwood notes - rich mahogany, black
teakwood, dark oak and frosted lavender - a woods-forward blend with a
small cool lavender lift, in weighable grams for one 200g jar candle.
It names the wick size and vessel width, gives melt/add/pour
temperatures, plain first-timer steps, a 10-14 day cure and a
burn-safety note. It is not the proprietary formula.

Bounty: https://make.fun/bounty/u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Python 3.13, standard library only. The script creates `/output` if it
does not exist and writes UTF-8 text within the 1-1000 character limit.

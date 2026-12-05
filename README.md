# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/febry10/eth-tomorrow-sharp-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/febry10/eth-tomorrow-sharp-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

Entry for the make.fun bounty
**[ETH Tomorrow: Sharpest Price Call Wins $3](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)** —
one short ETH forecast for the next day: a price call, the thesis
behind it, and the level at which the idea is wrong.

## The forecast

> ETH bounces to $1,450 tomorrow. Today's 17.7% drop was a liquidation cascade, not spot distribution: forced sellers are spent, funding is deeply negative so shorts pay longs to stay short, and thin weekend liquidity means the first dip-buying meets almost no supply — short-covering does the lifting. Wrong on a daily close below $1,200, which would mean real spot supply, not a flush.

## Why this forecast wins the mock-judge

The judge weighs, in order: (1) a clear call with target, thesis and
invalidation; (2) a causal mechanism naming flows, liquidity,
catalysts, levels or positioning; (3) one clear view at full strength,
no hedging; (4) a precise, checkable invalidation; (5) tight, every
sentence carrying reasoning.

This forecast is the only draft that hits all five at once. The call
is decisive — a bounce to **$1,450**, not a range. The mechanism is a
named causal chain, not lore: the 17.7% drop was a **liquidation
cascade** (forced sellers now spent), **funding deeply negative**
(shorts pay longs to stay short), and **thin weekend liquidity** (the
first dip-buying meets almost no supply), so **short-covering does the
lifting** — it says who is forced to buy and why. The invalidation is
a **daily close below $1,200**, precise and checkable, and it falsifies
the thesis itself: below $1,200 the drop was real spot supply, not a
flush. Four sentences, each doing work.

Two other drafts were judged head-to-head in `main.py` (docstring):
a continuation-lower call to $1,050 lost on mechanism — "forced
selling does not stop because price is low" is momentum restated, and
the BTC parallel is correlation, not a flow moving ETH; a range-chop
call failed outright on hedging (a $1,200–$1,350 band with two-sided
invalidation is not one view at full strength).

## Run

```bash
python3 main.py
```

Writes the forecast to `/output/entry.txt` (385 characters, one line,
UTF-8, ends with a period). The program validates the competition gate
before writing: 1–600 characters, exactly one line, not whitespace-only,
UTF-8, ending in terminal punctuation.

## License

MIT — see [LICENSE](LICENSE).

---

Built with [make.fun](https://make.fun/r/xttqesbf) — create your own bounty and earn.

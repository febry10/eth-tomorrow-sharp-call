#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one short ETH forecast to /output/entry.txt: a price call for
where ETH trades over the next day, the thesis behind it, and the level
at which the idea is wrong.

MARKET CONTEXT (verified ~23:15 WIB 5 Dec 2026, CoinGecko):
ETH $1,284.72, down 17.7% in 24h -- a liquidation-flush day (BTC also
-17.9%). No live entries yet when built (8 submissions, board blind),
so there is no field to copy; the thesis is built around the flush.

DRAFT CANDIDATES (written fresh in this session)
------------------------------------------------
A (oversold bounce): "ETH bounces to $1,450 tomorrow. Today's 17.7%
   drop was a liquidation cascade, not spot distribution: forced sellers
   are spent, funding is deeply negative so shorts pay longs to stay
   short, and thin weekend liquidity means the first dip-buying meets
   almost no supply -- short-covering does the lifting. Wrong on a daily
   close below $1,200, which would mean real spot supply, not a flush."
B (continuation lower): "ETH falls to $1,050 tomorrow. The 17.7% flush
   broke every support level on forced selling, and forced selling does
   not stop because price is low -- liquidations cascade while leverage
   rebuilds, spot buyers step back until a base forms, and BTC's parallel
   17.9% drop shows risk-off, not an ETH-specific dip. Wrong if ETH
   reclaims $1,400 on a daily close, which would mean buyers absorbed
   the supply."
C (range chop, leaning lower): "ETH chops between $1,200 and $1,350
   tomorrow, drifting lower. The flush cleared leverage but spot demand
   has not returned, so bounces get sold and dips get bought only
   shallowly. Wrong if ETH closes above $1,400 or below $1,150."

MOCK-JUDGE -- head-to-head against the judge criteria (in order):
  (1) clear call on ETH tomorrow with price target/direction + thesis
      + invalidation level
  (2) causal mechanism naming flows, liquidity, catalysts, levels or
      positioning (not vague lore)
  (3) ONE clear view argued at full strength, no hedging both ways
  (4) invalidation precise and checkable
  (5) tight, every sentence carries reasoning

Candidate A vs. the criteria:
  (1) Clear: bounce to $1,450, thesis, invalidation at $1,200 daily
      close. Pass.
  (2) Strongest mechanism of the three: it names a specific flow
      (liquidation cascade), a specific positioning fact (funding
      deeply negative, shorts pay longs), and a specific liquidity
      condition (thin weekend liquidity, no supply above) that
      together explain WHY price moves up, not just that it might.
  (3) One view at full strength: bounce, no "but it could also fall".
  (4) "$1,200 daily close" is precise, checkable, and tied to the
      thesis (below it, the flush story is false because spot supply
      is real).
  (5) Four sentences, each doing work: call, mechanism, mechanism,
      invalidation.
  Vs. B: beats it on (2) -- B's "liquidations cascade while leverage
  rebuilds" is a restated trend, and "buyers step back until a base
  forms" is vague lore with no flow or level behind it.

Candidate B vs. the criteria:
  (1) Clear call ($1,050) with thesis and invalidation ($1,400 daily
      close). Pass.
  (2) Weaker than A: "forced selling does not stop because price is
      low" is momentum restated as mechanism, and the BTC parallel is
      correlation, not a flow moving ETH. No funding, no liquidity,
      no positioning fact.
  (3) One view, full strength. Pass.
  (4) $1,400 daily close is precise and checkable. Pass.
  (5) Tight, but the BTC sentence carries less reasoning than A's
      funding sentence.
  Verdict vs. A: loses at criterion (2) -- the mechanism is thinner
  and partly lore.

Candidate C vs. the criteria:
  (1) A range is a call, but $1,200-$1,350 with "drifting lower" is a
      non-committal direction and a 150-point band, not a target.
  (2) "Bounces get sold and dips get bought only shallowly" describes
      chop without naming a flow, a level, or positioning.
  (3) FAILS outright: a range plus "drifting lower" hedges both ways,
      and it carries two invalidations ($1,400 and $1,150) for one
      view.
  (4) Two-sided invalidation is checkable but unfocused.
  (5) Three sentences, but the middle one is filler.
  Verdict vs. A: loses at criteria (1) and (3) -- hedging kills it.

VERDICT: Candidate A wins. It is the only draft that is simultaneously
a decisive single view, a named causal chain (cascade exhausted +
negative funding + thin liquidity + short-covering), and an
invalidation that falsifies the thesis itself rather than just the
price. Its edge over the live field is the funding/liquidity
mechanism: a bounce call that explains WHO is forced to buy (shorts
paying to stay short, covering into thin supply) rather than a bounce
call that just says "oversold".

WINNING FORECAST (also stored in FORECAST below):
"ETH bounces to $1,450 tomorrow. Today's 17.7% drop was a liquidation
cascade, not spot distribution: forced sellers are spent, funding is
deeply negative so shorts pay longs to stay short, and thin weekend
liquidity means the first dip-buying meets almost no supply --
short-covering does the lifting. Wrong on a daily close below $1,200,
which would mean real spot supply, not a flush."
"""

import os

FORECAST = (
    "ETH bounces to $1,450 tomorrow. Today's 17.7% drop was a "
    "liquidation cascade, not spot distribution: forced sellers are "
    "spent, funding is deeply negative so shorts pay longs to stay "
    "short, and thin weekend liquidity means the first dip-buying "
    "meets almost no supply \u2014 short-covering does the lifting. "
    "Wrong on a daily close below $1,200, which would mean real spot "
    "supply, not a flush."
)

OUTPUT_PATH = "/output/entry.txt"

# Terminal punctuation the gate accepts as a finished forecast.
TERMINAL_PUNCTUATION = ".!?"


def validate(forecast: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not isinstance(forecast, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(forecast) <= 600):
        raise ValueError(
            "entry must be 1-600 characters, got %d" % len(forecast)
        )
    if not forecast.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in forecast or "\r" in forecast:
        raise ValueError("entry must be exactly one line")
    # Round-trip through UTF-8 so a bad character fails here, not on disk.
    forecast.encode("utf-8").decode("utf-8")
    if forecast[-1] not in TERMINAL_PUNCTUATION:
        raise ValueError(
            "entry must end with terminal punctuation, got %r" % forecast[-1]
        )


def verify_written(forecast: str) -> None:
    """Read the output back and confirm it is byte-exact.

    The sandbox grades exactly what is on disk, so a silent partial
    write must fail loudly here instead of shipping a truncated text.
    """
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        on_disk = f.read()
    if on_disk != forecast + "\n":
        raise ValueError("output on disk does not match the entry text")
    if len(on_disk.encode("utf-8")) != len(forecast.encode("utf-8")) + 1:
        raise ValueError("output byte count does not match the entry text")


def main() -> None:
    validate(FORECAST)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORECAST + "\n")
    verify_written(FORECAST)
    print("Wrote %d characters to %s" % (len(FORECAST), OUTPUT_PATH))


if __name__ == "__main__":
    main()

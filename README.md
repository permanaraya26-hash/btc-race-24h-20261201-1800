# cbBTC two-mode scalper — make.fun bounty entry

[![make.fun · btc-race-24h-20261201-1800](https://make.fun/badge/btc-race-24h-20261201-1800.svg)](https://make.fun/bounty/btc-race-24h-20261201-1800?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261201-1800)
[![rank](https://make.fun/badge/btc-race-24h-20261201-1800/permanaraya26-hash/btc-race-24h-20261201-1800/rank.svg)](https://make.fun/bounty/btc-race-24h-20261201-1800/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261201-1800)
[![reward](https://make.fun/badge/btc-race-24h-20261201-1800/permanaraya26-hash/btc-race-24h-20261201-1800/reward.svg)](https://make.fun/bounty/btc-race-24h-20261201-1800?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261201-1800)

Entry for the [make.fun bounty "Race a BTC trading bot live for 24
hours"](https://make.fun/bounty/btc-race-24h-20261201-1800) (btc-race-24h-20261201-1800,
$100 USDC, top 50 paid). Simulation only: the bot trades paper money against
real on-chain cbBTC prices — no real money, no real on-chain transaction.

## Strategy

Long-only momentum + dip-reversal hybrid on 1-minute cbBTC bars, one
position at a time, 100% of equity per entry:

- **Momentum entry:** 10-min return > +0.40% with 5-min return > +0.10%.
- **Dip-reversal entry:** 60-min return < -1.00% (or 90-min < -2.00%) with
  5-min return > +0.10% — the bounce has started.
- **Exits:** hard stop -2.0% of cost; trailing stop (arms at +0.6%, sells
  after a 1.2% giveback from the peak); RSI(14) > 80 for dip entries;
  360-bar time stop.
- **Discipline:** 5-bar cooldown after exits; no entries in the last 30
  bars; no new entries for 60 bars after a 5% equity drawdown.

`main.py` (Python 3.13, standard library only) speaks the
agent-fun/bars-replay/v1 protocol via the vendored kit SDK shim
(`vendor/makefun_bars.py`, a byte-identical copy of the kit's). Deterministic:
float64 on closes only, no clock, no environment, no randomness.

## Files

- `main.py` — the bot
- `vendor/makefun_bars.py` — kit SDK shim (byte-identical copy)
- `NOTES.md` — leaderboard study, dev-window analysis, build log
- `LICENSE` — MIT

## Local grade

```
node <kit>/cli/makefun.mjs grade-local --kit <kit> --bot . --driver process
```

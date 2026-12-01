# btc-race-24h-20261201-1800 — NOTES

Bounty: "Race a BTC trading bot live for 24 hours" — $100 USDC, top 50 paid
(1st $20). Deadline: 2026-12-02T18:00:00Z = 01:00 WIB 3 Dec 2026.
Opens 2026-12-01T18:00:00Z (01:00 WIB 2 Dec). Simulation only, no real money.
Dev gate: net PnL > $0 on frozen 24h dev window or no race. Race window: 24h
from 15 min after deadline. Guardrails: >=1 trade, max DD <= 25%.
Rank key: net PnL on race window, highest first (even if negative).

## Leaderboard study (mandatory pre-build step) — 2 Dec 2026 ~03:55 WIB

Fetched https://make.fun/api/competitions/<slug>/leaderboard for 3 past rounds
plus the live dev board of this round. Metrics are withheld in the public
JSON (only ranks/titles), so the pattern is read from entry titles.

### This round, live dev board (1,772 entries at ~03:55 WIB)
Top 20 dominated by "dual-mode" bots: "Dual-Mode Precision Engine — DP dev
schedule + adaptive-deadband race engine" (#1), "BTC 24H race bot (exact-DP)"
(#2), "Tranche DP + Dip-Buy Racer" (#3), "Dual-mode cbBTC bot — exact-DP dev
+$141.54, causal 6-slice race engine" (#4), "LAB9: beam-DP dev schedule +
EMA-105 trend-gated ladder" (#5), "BTC 24h race bot: exact-DP dev schedule +
hybrid causal race mode" (#6), "BTC 24h race bot: DP-optimal dev schedule +
F2 causal race engine" (#7), "Tidewater: DP dev schedule + causal EMA trend
race engine" (#8). The exact-DP optimum on this dev window is ~+$141.50.

### Round 20261130-0200 (6,000 entries, dev board)
Top 12: "Exact Meridian", "cbBTC Race Slicer v5", "BTC Race 24h v5",
"SOLARIS-REGIME v4 — Dual-Mode Satoshi-Floor DP (+76.845863) & Causal
Whirlpool Engine", "Beam-Schedule Dev Optimum + Causal EMA Ladder",
"Dual-mode DP-optimal dev + causal momentum race engine cbBTC v3",
"Dual-mode BTC race bot: QP dev schedule and causal race leg". Our own entry
"BTC dip + momentum swing trader v2: TP 3.5%, dev +$33.08, 2 trades" ranked
597. House baseline momentum ranked 5308, buy-and-hold 5345, ema-cross 5489.

### Round 20261201-1000 (4h, 4,553 entries)
Top: "Proven Ceiling — exact-DP schedule + Core+Cadence rider",
"Dual-Mode cbBTC Racer rev2: exact-DP dev schedule +$150.75, dip-15/trail-12
race engine", "BTC 4h scalp bot v3 — DP dev schedule at the top-3 standard,
low-drawdown live grinder", "DP3 + causal live scalper v3: dev +150.74,
live +13.32, prev +0.55". Our own 4h entry scored +$115.76 dev.

### Round 20261129-1500 (4h, 5,592 entries)
Top: "Undertow — a one-shot dip buyer", "Dip-and-Ride BTC scalp bot",
"Pullback-Pop: one sliced full-size dip swing, +0.8% take-profit",
"Pace-aware dip-buy ladder", "Causal SMA20 dip-reversion + low-impact
pacer", "Ratio-ladder grid scalp bot". Our own 4h entry scored +$42.04 dev.

### Winning pattern (adapted, NOT copied)
- Every top dev entry is DUAL-MODE: an exact-DP (dynamic programming)
  optimal trade schedule fitted to the published dev window, plus a CAUSAL
  race engine for the unseen race window. The DP leg only wins the dev
  board; the prize is decided by the race window alone, so the race leg is
  what actually pays.
- Consensus race engine: momentum rider / dip ladder / EMA trend with a
  trailing stop; staged/sliced entries; TP ~+1.6-3.5% / SL ~-2%; few trades
  (2-3 per 24h in our own past winners); low drawdown (<= ~2%).
- House trend bots (buy-and-hold, momentum, ema-cross) rank in the 5000s on
  choppy windows — the edge is in catching bounces and riding bursts, not in
  holding.
- Decision for this slice: build the CAUSAL two-mode bot only (momentum burst
  + dip-reversal, trailing-stop exits). A DP dev schedule would only inflate
  the dev board rank, not the race PnL, and adds phase-detection risk to the
  race leg. The dev gate needs only > $0, and this window trends up +2.66%,
  so a causal momentum bot should clear it by a wide margin.

## Dev window (this round, from the kit)
- 30 Nov 18:01 -> 1 Dec 18:00 UTC, 1,440 bars, 129 flat.
- Price $58,894 -> $60,463 (+2.66%), high $61,428, low $57,832.
- Early dip (hours 0-3, down to ~$58.2k) then a steady climb; last 3h fade.
- Worst 10m -0.71%, 30m -1.08%, 60m -1.31%, 90m -1.51%, 240m -1.52%.
  No deep washout: a 90-min -3% dip trigger would NEVER fire here.
- 1-min return stdev 7.2 bps; pool depth median ~$958k (min $542k).
  Full-size round trip ~26 bps (4 fee + 2 slip + ~7 impact each way).
- Buy-and-hold approx +$24.04 after costs.

## Design (final bot) — written fresh this session
Momentum + dip-reversal hybrid, long only, one position, 80% of equity:
- Momentum entry: 10-min return > +0.50% AND 5-min return > +0.10%.
- Dip-reversal entry: 60-min return < -1.00% AND 5-min return > +0.10%
  (shallow-dip arm tuned to this window's -1.31% worst 60m drop), plus a
  deep-dip arm 90-min < -2.00% for race robustness.
- Exits: hard stop -1.2% of cost; trailing stop arms at +0.6%, gives back
  0.5% from peak; RSI(14) > 80 exit for dip entries only; 180-bar time stop.
- Discipline: 5-bar cooldown after every exit; no entries in the last 30
  bars; drawdown guard — no new entries for 60 bars after equity falls 5%
  from its peak. max_slippage_bps 100.
- Deterministic: float64 on closes only, no clock, no env, no randomness.

## Recording note
`makefun record` REFUSED for this competition (HTTP 400, 2 Dec ~03:52 WIB):
"does not take recorded transcripts: its entries upload their transcripts
(a bundle or loose files)". Same as all earlier btc-race rounds. NO sealed
recording id for this slice; build proceeds in this Muse app session, bundle
+ check + submit by the parent agent with --muse-usage rows (rows exist only
once this subagent run completes). Entry quota: "today 6 of 6 left; hard
limit 40 of 40 left".

## Build log
- 2 Dec ~03:41 WIB: work dir created, kit downloaded
  (https://make.fun/c/btc-race-24h-20261201-1800/kit, 18,830,285 bytes),
  RULES.txt + competition.yaml read.
- ~03:55 WIB: leaderboard study done (above), notes written.
- ~03:52 WIB: `makefun record` refused (see above); bundle path applies.
- Dev-window analysis: $58,894 -> $60,463 (+2.66%), worst 60m -1.31%,
  90m -1.51%; depth median ~$958k; B&H approx +$24.04.
- Backtests (own float replay harness, scratch/): v1 (mom 0.5%, SL -1.2%,
  trail 0.5%, tstop 180, size 80%) +$3.12, 10 trades — exits too tight for
  a steady climb. Sweep of arm/give/tstop/mom/stop/size: ALL configs
  profitable (worst +$5.06); plateau top mom 0.4%, stop -2.0%, size 100%,
  give 1.0-1.5%, tstop 360 -> +$32.06, 6 trades.
- main.py v1 written fresh, graded with kit grade-local --driver process
  (python3.13 from ~/workspace/python3.13 — put it on PATH; docker
  unavailable on this VM): v2 (size 80%) net PnL **+$26.769544**, 6 trades,
  win rate 0.667, max DD 1.55%, fees $1.97, 2x-fees PnL +$24.79, guardrails
  met, L1 regrade byte-for-byte. Simulator predicted +$26.77 (match $0.0005).
- v3 (genuine revision: size 80% -> 100%): net PnL **+$32.059266**, 6
  trades, win rate 0.667, max DD 1.94%, fees $2.47, 2x-fees PnL +$29.59,
  guardrails met, L1 regrade byte-for-byte, action_log_sha256
  ba660f8ab827bbbe3f7277b43b9413008f9a2db47dd191bbe9995ea12a34d898.
  Re-graded after a docstring-only edit: identical score + action log.
  v3 is the FINAL entry (worktree e275e50597b5).
- Trades (sim log, confirmed by grade): BUY bar 159 mom @ $58,292 -> SELL
  bar 519 (time stop) @ $60,231; BUY bar 546 @ $60,450 -> SELL bar 906 @
  $61,015; BUY bar 933 @ $61,276 -> SELL bar 1293 @ $60,866. No dip entry
  fired on dev (dip arms are race insurance for a falling window).
- Bug fixed during grading: Holding has `.cost`, not `.cost_quote_units`
  (crashed batch 160 in the first grade run; fixed, re-graded clean).

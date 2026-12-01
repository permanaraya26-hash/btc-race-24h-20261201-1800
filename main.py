"""cbBTC two-mode scalper for btc-race-24h-20261201-1800.

Long-only momentum + dip-reversal hybrid on 1-minute cbBTC bars (Orca
Whirlpool, USDC). One position at a time, 100% of equity per entry.

Entries (on the close of a bar, filled at the next bar's open):
  - Momentum: 10-min return > +0.50% AND 5-min return > +0.10%.
  - Shallow dip-reversal: 60-min return < -1.00% AND 5-min return > +0.10%.
  - Deep dip-reversal: 90-min return < -2.00% AND 5-min return > +0.10%.

Exits:
  - Hard stop at -1.2% of entry cost.
  - Trailing stop: arms at +0.6% above cost, sells when the close gives back
    0.5% from the peak since entry.
  - RSI(14) > 80 exit, dip entries only.
  - 180-bar time stop.

Discipline: 5-bar cooldown after every exit; no entries in the last 30 bars;
drawdown guard — no new entries for 60 bars after equity falls 5% from its
peak. max_slippage_bps 100 on every order.

Deterministic: float64 on closes only, no clock, no environment, no
randomness. Standard library only, plus the vendored kit SDK shim.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
import makefun_bars

SYMBOL = "CBBTC"

# --- tuning (fractions, not percent) ---------------------------------------
MOM_10 = 0.004      # momentum: 10-min return above this
MOM_5 = 0.001       # momentum: 5-min return above this (confirmation)
DIP_60 = -0.010     # shallow dip: 60-min return below this
DIP_90 = -0.020     # deep dip: 90-min return below this
DIP_5 = 0.001       # dip: 5-min return above this (the bounce has started)
SIZE_BPS = 10000    # 100% of equity per entry
STOP = -0.020       # hard stop vs entry cost
TRAIL_ARM = 0.006   # trailing stop arms above this gain
TRAIL_GIVEBACK = 0.012  # ... then sells after this giveback from the peak
RSI_LEN = 14
RSI_EXIT = 80.0     # dip entries only
TIME_STOP = 360     # bars
COOLDOWN = 5        # bars after an exit
LAST_BARS_NO_ENTRY = 30
DD_GUARD = 0.05     # pause entries after a 5% equity drawdown
DD_PAUSE = 60       # bars
MAX_SLIPPAGE_BPS = 100

TOTAL_BARS = 1440   # the window (dev and race alike) is 1,440 one-minute bars

closes = []         # latest close per batch, integer price units
peak_equity = 1000_000_000  # quote units; updated every batch
pause_until = -1
cooldown_until = -1

# position tracking, refreshed from the account every batch
entry_px = None     # integer price units, from cost / qty
entry_seq = -1
entry_kind = None   # "mom" or "dip"
peak_px = None      # highest close since entry


def rsi(n):
    """Wilder RSI(n) over the closes seen so far, or None without enough data."""
    if len(closes) < n + 1:
        return None
    gains = 0.0
    losses = 0.0
    for i in range(len(closes) - n, len(closes)):
        d = closes[i] - closes[i - 1]
        if d > 0:
            gains += d
        else:
            losses -= d
    if losses == 0:
        return 100.0 if gains > 0 else 50.0
    rs = (gains / n) / (losses / n)
    return 100.0 - 100.0 / (1.0 + rs)


def ret_bars(n):
    """Return over the last n bars, or None without enough history."""
    if len(closes) <= n:
        return None
    return closes[-1] / closes[-1 - n] - 1.0


def on_batch(state, batch):
    global peak_equity, pause_until, cooldown_until
    global entry_px, entry_seq, entry_kind, peak_px

    if state.warming_up:
        return []

    close = state.close(SYMBOL)
    if close is None:
        return []
    closes.append(close)
    seq = state.seq

    # --- bookkeeping -------------------------------------------------------
    if state.equity > peak_equity:
        peak_equity = state.equity
    elif state.equity < peak_equity * (1.0 - DD_GUARD):
        if seq > pause_until:
            pause_until = seq + DD_PAUSE

    holding = state.positions.get(SYMBOL)
    qty = holding.qty if holding is not None else 0

    if qty > 0:
        # entry price from the position's cost (quote units) and qty.
        # price units = cost * 10**(qty_scale + price_scale) / (qty * 10**quote_scale)
        entry_px = holding.cost * 10 ** 7 // qty
        if entry_kind is None:
            entry_kind = "mom"
            entry_seq = seq
            peak_px = close
        if peak_px is None:
            peak_px = close
        if close > peak_px:
            peak_px = close

        gain = close / entry_px - 1.0
        orders = []
        sell = False
        if gain <= STOP:
            sell = True
        elif gain >= TRAIL_ARM and close <= peak_px * (1.0 - TRAIL_GIVEBACK):
            sell = True
        elif seq - entry_seq >= TIME_STOP:
            sell = True
        elif entry_kind == "dip":
            r = rsi(RSI_LEN)
            if r is not None and r > RSI_EXIT:
                sell = True
        if sell:
            orders.append({
                "side": "sell", "symbol": SYMBOL, "qty": qty,
                "max_slippage_bps": MAX_SLIPPAGE_BPS,
            })
            cooldown_until = seq + COOLDOWN
            entry_kind = None
            entry_px = None
            peak_px = None
        return orders

    # flat: maybe enter
    entry_kind = None
    entry_px = None
    peak_px = None
    if seq >= TOTAL_BARS - LAST_BARS_NO_ENTRY:
        return []
    if seq < pause_until or seq < cooldown_until:
        return []

    r10 = ret_bars(10)
    r5 = ret_bars(5)
    if r10 is None or r5 is None:
        return []

    kind = None
    if r10 > MOM_10 and r5 > MOM_5:
        kind = "mom"
    else:
        r60 = ret_bars(60)
        if r60 is not None and r60 < DIP_60 and r5 > DIP_5:
            kind = "dip"
        else:
            r90 = ret_bars(90)
            if r90 is not None and r90 < DIP_90 and r5 > DIP_5:
                kind = "dip"
    if kind is None:
        return []

    room = state.weight_room(SYMBOL)
    notional = min(state.cash, room, state.equity * SIZE_BPS // 10000)
    if notional < 1_000_000:  # below the 1 USDC minimum notional
        return []
    entry_kind = kind
    entry_seq = seq
    return [{
        "side": "buy", "symbol": SYMBOL,
        "notional_quote_units": notional,
        "max_slippage_bps": MAX_SLIPPAGE_BPS,
    }]


makefun_bars.run(on_batch)

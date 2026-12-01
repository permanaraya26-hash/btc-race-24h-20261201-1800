# CHECKPOINT — btc-race-24h-20261201-1800 (slice 1, final for this slice)

Slice: 2 Dec 2026 ~03:41–04:30 WIB (one 90-min slice, build only — no repo,
no bundle, no check, no submit; parent handles those).

## Graded score (practice/dev only — dev window, NOT the race)
- FINAL v3: **net PnL +$32.059266 USDC** (return +3.21%), 6 trades,
  win rate 0.667, max drawdown 1.94%, exposure 0.75, Sharpe 0.034,
  fees $2.471, net PnL at 2x fees +$29.591, 0 rejected orders.
- Guardrails met (≥1 trade, DD ≤ 25%). Dev gate PASSED by a wide margin
  (needs > $0). L1 regrade reproduced byte for byte (deterministic).
- action_log_sha256 ba660f8ab827bbbe3f7277b43b9413008f9a2db47dd191bbe9995ea12a34d898
- result_sha256 83f066181988ad10285523fde028cfe0675a983c804cb9e9558d69b93e571b13
  (v2 run; v3 differs only in size — see NOTES.md. Local result_sha256 never
  equals the server's anyway: local node v24.22.1 vs server node v26.13.1.)
- v2 (size 80%): +$26.769544, 6 trades, max DD 1.55% — superseded by v3.
- Worktree at final grade: e275e50597b5 (5 files).

## Files changed (entry dir ~/workspace/makefun/btc-race-24h-20261201-1800/)
- main.py — the bot (Python 3.13, stdlib + vendored SDK shim). v1 → v2
  (mom 0.5%→0.4%, stop -1.2%→-2.0%, trail giveback 0.5%→1.2%, time stop
  180→360) → v3 (size 80%→100%). Also fixed Holding `.cost` attribute bug.
- vendor/makefun_bars.py — byte-identical copy of the kit SDK shim.
- LICENSE — MIT, with SPDX-License-Identifier line.
- README.md — strategy, badges, local-grade command.
- NOTES.md — leaderboard study, dev-window analysis, build log.
- CHECKPOINT.md — this file.
- Scratch (not part of the entry): ~/workspace/makefun/btc-race-24h-20261201-1800-scratch/
  (sim.py, sweep1.py, sweep2.py, trades.py).
- Kit: ~/workspace/makefun/btc-race-24h-20261201-1800-kit/ (+ .tar.gz).

## Recording
`makefun record` REFUSED (HTTP 400, 2 Dec ~03:52 WIB): this competition
takes transcript uploads, not recorded transcripts — same as all earlier
btc-race rounds. NO sealed recording id for this slice. Build is in this
Muse app session; parent bundles with --muse-usage rows (rows exist only
once this subagent run completes) and submits with --repo-url.
Entry quota at record attempt: "today 6 of 6 left; hard limit 40 of 40 left".

## Remaining failures / open items
- None blocking: local grade passes, deterministic, guardrails met.
- Parent still to do: create public repo permanaraya26-hash/btc-race-24h-20261201-1800
  (main.py at root, LICENSE, README with 3 make.fun badges,
  .makefun/owner.json wallet BAvym7Fsk8ng4TwKGyj5ZWKog1jkKu3yBTi2F1KPnWAS,
  repo About naming make.fun + bounty page + topics), bundle transcripts
  (prompt = Adhi's exact words "kalo ada event baru lu langsung aja kerjain",
  --prompt-origin other, --prompt-via scheduled watch run, --provider meta
  --model muse-spark-1.3, --muse-usage rows for this session), run makefun
  check, submit --repo-url before deadline 2026-12-02T18:00:00Z (01:00 WIB
  3 Dec 2026). Note: this entry's thinking_revised needs ≥2 assistant
  messages writing main.py — this session has v1 write + v2 edit + v3 edit
  + bug-fix edit + docstring edit, so it is covered.
- Honest limits: dev ≠ race. +$32.06 comes from riding a steady +2.66%
  climb; if the race window falls, the bot's -2% stop and DD guard cap the
  damage but it may end near zero or slightly negative. No dip entry fired
  on dev — the dip arms are untested on this window (race insurance only).

## Handoff to parent (repo → bundle → check → submit)
Kit CLI: ~/workspace/makefun/btc-race-24h-20261201-1800-kit/btc-race-24h-20261201-1800-kit/cli/makefun.mjs
Grade command: PATH=$HOME/workspace/python3.13/python/bin:$PATH node <kit>/cli/makefun.mjs grade-local --kit <kit> --bot <entry> --driver process

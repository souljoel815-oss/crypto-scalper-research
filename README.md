# Crypto Scalper — Research Data Pipeline

A production-grade **real-time market-data pipeline** that captures high-frequency Binance Futures data over websockets and turns it into **clean, commission-aware, QA'd research datasets** ready for ML model training.

### 🟢 [▶ Live Demo](https://scalper.107-148-158-132.sslip.io) &nbsp;·&nbsp; [🌐 Portfolio](https://portfolio.107-148-158-132.sslip.io)

> 🔒 This is a **showcase repo**. Full source available on request.

---

## Live dashboard

Real-time monitoring of the pipeline and testnet trader — heartbeat stats, open/closed positions, execution gate, and per-symbol P&L:

![Crypto Scalper live dashboard](./docs/screenshots/dashboard-live.png)

---

## The problem

Before you can train a scalping model, you need **trustworthy data**. Raw exchange streams are noisy, unaligned, and naïve labels ignore real trading costs — so models look great in backtest and fail live. This project is the **data-engineering foundation** that fixes that: capture cleanly, label honestly (with commissions), and **prove** the dataset's quality before any training begins.

## The solution

A modular pipeline deployed as a long-running service:

1. **Collector** — async websocket capture of `aggTrade`, `bookTicker`, and `markPrice` streams, persisted as raw events.
2. **Bar builder** — assembles aligned bars from the raw event stream.
3. **Snapshot generator** — point-in-time market-state snapshots.
4. **Label engine** — **commission-aware** labeling so targets reflect real net outcomes.
5. **Cost model** — explicit, persisted fee/slippage assumptions.
6. **Dataset QA + replay audit** — validates integrity and reproduces results to catch mismatches before training.

### Proven on real captured data
On a live capture window the pipeline processed **60,342 raw websocket events** across BTC/ETH/SOL and produced a combined research dataset, summary, cost config, and QA report end-to-end.

## Architecture

See [`docs/architecture.md`](./docs/architecture.md).

## Tech stack

| Area | Tools |
|---|---|
| Ingestion | `websockets`, `asyncio` |
| Processing | Python, NumPy/Pandas-style transforms |
| Quality | dataset QA module + replay-audit tooling |
| Ops | Linux `systemd` service, health monitoring, VPS deployment |

## Key engineering decisions

- **Commission-aware labels** — targets account for fees/slippage, not just price moves.
- **Replay auditing** — re-runs the pipeline to detect non-determinism / mismatches (root-caused and fixed).
- **Non-disruptive deploys** — Phase 2 tooling added without touching the live collector.
- **Health monitoring** — collector liveness and capture-rate checks.

## Illustrative code

A representative, non-proprietary excerpt is in
[`samples/illustrative_interface.py`](./samples/illustrative_interface.py).
The labeling logic, cost model internals, and strategy are **not** included.

---

> ⚠️ **Disclaimer:** Research / data-engineering tool. Not financial advice; no live trading with real funds.

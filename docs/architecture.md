# Architecture — Crypto Scalper Research Pipeline

```mermaid
flowchart LR
    subgraph Live["Live capture (systemd service)"]
        WS[Binance Futures\nwebsockets] --> COL[ws_collector\naggTrade · bookTicker · markPrice]
        COL --> RAW[(raw_data/\nevents)]
        COL --> HM[health_monitor]
    end
    RAW --> BAR[bar_builder] --> BARS[(bars/)]
    BARS --> SNAP[snapshot_generator]
    SNAP --> LBL[label_engine\ncommission-aware]
    COST[cost_model\nfees + slippage] --> LBL
    LBL --> DS[(research_dataset.jsonl)]
    DS --> QA[dataset_qa]
    DS --> AUD[replay_audit\ndeterminism check]
    QA --> REP[(QA report + summary)]
    AUD --> REP
    REP --> TRAIN[Ready for ML training]
```

## Notes
- **Capture and processing are decoupled** — the collector keeps running while datasets are rebuilt.
- **Honest labels** — the cost model feeds the label engine so targets are net of trading costs.
- **Trust before training** — QA + replay audit gate the dataset; nothing trains on unverified data.

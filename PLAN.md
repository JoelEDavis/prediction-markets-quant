prediction-market-maker/
│
├── README.md
├── pyproject.toml
├── uv.lock
├── Makefile
├── .env.example
├── .gitignore
│
├── config/
│   ├── development.yaml
│   ├── backtest.yaml
│   ├── paper_trading.yaml
│   └── strategies/
│       ├── baseline.yaml
│       ├── favourite_longshot.yaml
│       └── information_aware.yaml
│
├── data/
│   ├── raw/
│   ├── processed/
│   ├── features/
│   └── reference/
│
├── notebooks/
│   ├── 01_paper_replication.ipynb
│   ├── 02_favourite_longshot_bias.ipynb
│   ├── 03_category_analysis.ipynb
│   ├── 04_wallet_analysis.ipynb
│   ├── 05_feature_exploration.ipynb
│   └── 06_model_evaluation.ipynb
│
├── src/
│   └── prediction_market_maker/
│       │
│       ├── __init__.py
│       │
│       ├── data/
│       │   ├── ingestion.py
│       │   ├── market_data.py
│       │   ├── trade_data.py
│       │   ├── wallet_data.py
│       │   ├── orderbook.py
│       │   └── storage.py
│       │
│       ├── research/
│       │   ├── replication.py
│       │   ├── favourite_longshot.py
│       │   ├── category_analysis.py
│       │   ├── wallet_analysis.py
│       │   └── statistics.py
│       │
│       ├── features/
│       │   ├── market_features.py
│       │   ├── orderbook_features.py
│       │   ├── wallet_features.py
│       │   └── event_features.py
│       │
│       ├── models/
│       │   ├── base.py
│       │   ├── probability.py
│       │   ├── returns.py
│       │   ├── adverse_selection.py
│       │   ├── calibration.py
│       │   └── evaluation.py
│       │
│       ├── market_making/
│       │   ├── fair_value.py
│       │   ├── quoting.py
│       │   ├── spreads.py
│       │   ├── inventory.py
│       │   ├── risk.py
│       │   └── strategies/
│       │       ├── base.py
│       │       ├── baseline.py
│       │       ├── favourite_longshot.py
│       │       └── information_aware.py
│       │
│       ├── execution/
│       │   ├── exchange.py
│       │   ├── order_manager.py
│       │   ├── order_state.py
│       │   ├── fills.py
│       │   └── reconciliation.py
│       │
│       ├── backtesting/
│       │   ├── engine.py
│       │   ├── event.py
│       │   ├── orderbook_simulator.py
│       │   ├── execution_simulator.py
│       │   ├── portfolio.py
│       │   ├── metrics.py
│       │   └── reporting.py
│       │
│       ├── monitoring/
│       │   ├── logging.py
│       │   ├── performance.py
│       │   └── alerts.py
│       │
│       └── common/
│           ├── types.py
│           ├── enums.py
│           ├── datetime.py
│           └── exceptions.py
│
├── tests/
│   ├── unit/
│   │   ├── test_orderbook.py
│   │   ├── test_fair_value.py
│   │   ├── test_quoting.py
│   │   ├── test_inventory.py
│   │   └── test_risk.py
│   │
│   ├── integration/
│   │   ├── test_data_pipeline.py
│   │   ├── test_execution.py
│   │   └── test_backtesting.py
│   │
│   └── fixtures/
│
├── scripts/
│   ├── download_data.py
│   ├── build_dataset.py
│   ├── run_replication.py
│   ├── train_models.py
│   └── run_backtest.py
│
├── reports/
│   ├── research/
│   ├── model_evaluation/
│   └── backtests/
│
└── infrastructure/
    ├── docker/
    └── monitoring/
# Prediction Market Market Maker
## Quantitative Research & Engineering Plan

**Objective:** Research, develop and evaluate a systematic market-making strategy for binary prediction markets, investigating whether structural pricing inefficiencies - particularly the favourite-longshot bias - can generate persistent, risk-adjusted trading returns.

**Research foundation:** *The Favorite-Longshot Bias in Prediction Markets: Evidence from Polymarket* (arXiv:2609.12878).

---

## 1. Research objectives

The project will investigate three hypotheses:

1. **Favourite-longshot bias:** Low-probability contracts are systematically overpriced, creating opportunities to provide liquidity to longshot buyers.
2. **Category-specific inefficiencies:** Pricing inefficiencies differ across market categories, making category-specific market-making strategies more effective than universal models.
3. **Predictable adverse selection:** Trading behaviour, wallet characteristics and order-flow patterns contain information about the likelihood of being adversely selected as a market maker.

The ultimate objective is to establish whether these effects can be translated into executable market-making alpha after accounting for transaction costs, inventory risk, execution constraints and adverse selection.

## 2. Phase 1 - Empirical research and replication

**Objective:** Reproduce the paper's findings and establish a reliable research dataset.

### Research
- Understand the paper's methodology, assumptions and limitations.
- Investigate the construction of parent events and child markets.
- Examine how purchase prices, market outcomes and returns are calculated.
- Understand the differences between dollar-weighted and equally weighted returns.

### Data
- Acquire historical Polymarket trade data.
- Collect market metadata and resolution outcomes.
- Reconstruct historical prices and trading activity.
- Investigate wallet-level trading histories.
- Collect historical order-book data where available.

### Analysis
- Replicate returns across contract price buckets.
- Measure favourite-longshot bias.
- Compare market categories.
- Compare parent-event and child-market weighting.
- Analyse wallet-level behaviour.
- Investigate the relationship between market activity and realised returns.

### Deliverable
A reproducible research notebook and dataset demonstrating whether the paper's central findings can be independently replicated.

## 3. Phase 2 - Predictive modelling

**Objective:** Determine whether market characteristics can predict future returns and adverse selection.

### Feature engineering

Investigate predictive features across four categories:

**Market characteristics**
- Implied probability.
- Time to resolution.
- Trading volume.
- Market liquidity.
- Bid/ask spread.
- Price volatility.

**Order-book characteristics**
- Bid/ask depth.
- Order-book imbalance.
- Price impact.
- Order-flow imbalance.
- Changes in available liquidity.

**Trader characteristics**
- Wallet trading history.
- Historical longshot preference.
- Trading frequency.
- Historical profitability.
- Trade size and direction.

**Event characteristics**
- Market category.
- Related market probabilities.
- Event complexity.
- Time-sensitive information.
- Correlation between related outcomes.

### Models
- Logistic regression as a baseline.
- Gradient boosting / XGBoost.
- Probability calibration.
- Time-series and rolling-window models.
- Bayesian probability estimation.

### Target variables
- Future contract returns.
- Probability of adverse selection.
- Short-term price movements.
- Expected market-maker markout.
- Expected profitability of providing liquidity.

### Evaluation
- Out-of-sample validation.
- Time-based train/test splits.
- Feature importance.
- Calibration error.
- Performance by market category.
- Robustness across market regimes.

### Deliverable
A predictive research framework identifying which market characteristics and trading behaviours provide statistically meaningful information.

## 4. Phase 3 - Market-making engine

**Objective:** Develop an event-driven market-making system capable of generating and managing two-sided quotes.

### Fair-value estimation
- Estimate the underlying probability of each contract.
- Incorporate market prices and predictive model outputs.
- Adjust for correlated outcomes.
- Update estimates as new information arrives.

### Quoting strategy
- Calculate optimal bid and ask prices.
- Dynamically adjust spreads based on volatility and liquidity.
- Incorporate favourite-longshot bias into quote adjustments.
- Account for expected adverse selection.
- Adjust quotes based on order-flow information.

### Inventory management
- Track accumulated YES and NO positions.
- Skew quotes to reduce unwanted inventory.
- Establish maximum position limits.
- Manage exposure across related markets.
- Incorporate time-to-resolution risk.

### Execution management
- Submit and cancel orders.
- Handle partial fills.
- Track outstanding orders.
- Manage exchange connectivity.
- Reconcile positions and balances.
- Implement execution and risk controls.

### Deliverable
A functioning market-making engine capable of processing market data, calculating fair values, generating quotes and managing simulated orders.

## 5. Phase 4 - Backtesting and simulation

**Objective:** Establish whether the strategy produces genuine, repeatable trading alpha.

Build an event-driven simulator that reconstructs market conditions and simulates the execution of market-making strategies.

### Execution simulation
- Historical order-book reconstruction.
- Queue-position modelling.
- Partial fills.
- Cancellation latency.
- Order priority.
- Transaction costs and fees.
- Liquidity constraints.

### Strategies to compare

**Strategy A - Baseline market maker**
- Quote around estimated fair value.
- Maintain a relatively constant spread.
- Basic inventory controls.

**Strategy B - Favourite-longshot market maker**
- Incorporate observed favourite-longshot bias.
- Adjust quotes based on contract probability.
- Investigate category-specific effects.

**Strategy C - Information-aware market maker**
- Incorporate predictive model outputs.
- Adjust quotes using order-flow and wallet behaviour.
- Dynamically account for adverse selection.

### Performance metrics
- Net and gross P&L.
- Spread capture.
- Realised and unrealised returns.
- Sharpe ratio.
- Maximum drawdown.
- Inventory utilisation.
- Capital efficiency.
- Adverse selection.
- Markout at 1m, 5m, 30m and 1h.
- Returns by market category.

### Deliverable
A realistic backtesting framework comparing the three strategies and identifying the sources of profitability and risk.

## 6. Phase 5 - Paper trading and live deployment

**Objective:** Validate the strategy under live market conditions before committing capital.

### Paper trading
- Connect to permitted market-data APIs.
- Process live order-book updates.
- Generate quotes in real time.
- Simulate order execution.
- Monitor model performance.
- Compare simulated fills against actual market activity.

### Live deployment
Subject to UK regulatory requirements and platform eligibility:

- Identify an exchange that permits the intended activity.
- Establish account and API access.
- Implement live execution.
- Introduce strict capital and exposure limits.
- Monitor execution quality and profitability.
- Reconcile all transactions and settlement outcomes.

**Important:** UK access restrictions on Polymarket and Kalshi mean live trading cannot simply be assumed to be available. Research, historical data analysis and simulation should be kept separate from live trading permissions.

## 7. Technology stack

| Component | Technology |
|---|---|
| Core development | Python |
| Data processing | Polars, pandas, NumPy |
| Research database | DuckDB |
| Production database | PostgreSQL |
| Analytical storage | ClickHouse |
| Market connectivity | REST, WebSockets, asyncio |
| Modelling | scikit-learn, XGBoost, SciPy |
| Backtesting | Custom event-driven simulator |
| Infrastructure | Docker |
| Monitoring | Prometheus, Grafana |
| Testing | pytest |
| Version control / CI | GitHub Actions |

Potential future extensions include Rust for performance-critical components and distributed processing for larger datasets.

## 8. Project milestones

| Milestone | Outcome |
|---|---|
| M1 | Paper replication and data acquisition |
| M2 | Empirical analysis and hypothesis testing |
| M3 | Predictive modelling |
| M4 | Market-making engine |
| M5 | Event-driven backtesting |
| M6 | Strategy comparison and optimisation |
| M7 | Live paper trading |
| M8 | Permitted live deployment |

Progression should be evidence-driven rather than calendar-driven. Each milestone should produce a working, reproducible deliverable before moving on.

## 9. Success criteria

The project will be considered successful if it demonstrates:

1. Independent replication of the paper's findings.
2. Statistically significant and out-of-sample predictive signals.
3. A functioning event-driven market-making engine.
4. Realistic execution simulation.
5. Positive net returns after transaction costs and adverse selection.
6. Robust performance across multiple market categories and time periods.
7. Reproducible research and production-quality engineering.

A positive backtest alone is insufficient. The strategy must demonstrate that its apparent edge survives realistic execution assumptions and genuinely tradable market conditions.

---

## Final objective

Develop a research-backed, production-quality prediction-market market-making platform that combines empirical market research, statistical modelling, exchange connectivity, execution engineering and systematic risk management.

The project should demonstrate both quantitative research capability and the software engineering skills required to build and operate systematic trading infrastructure.
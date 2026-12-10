from prediction_markets_quant.data.vendors.kalshi.client import KalshiClient


def test_kalshi_api():
    client = KalshiClient()
    try:
        status = client.get_exchange_status()

        data = status.json()

        assert status.status_code == 200
        assert isinstance(data, dict)
        assert "exchange_active" in data
        assert "trading_active" in data
        assert isinstance(data["exchange_index_statuses"], list)

    finally:
        client.close()


def test_kalshi_historical_cutoff():
    client = KalshiClient()
    try:
        cutoff = client.get_historical_cutoff()

        data = cutoff.json()

        assert cutoff.status_code == 200
        assert isinstance(data, dict)
        assert "market_positions_last_updated_ts" in data
        assert "market_settled_ts" in data
        assert "orders_updated_ts" in data
        assert "trades_created_ts" in data

    finally:
        client.close()


def test_kalshi_historical_markets():
    client = KalshiClient()
    try:
        markets = client.get_historical_markets(params={"limit": 10})

        data = markets.json()

        assert markets.status_code == 200
        assert isinstance(data, dict)
        assert isinstance(data["markets"], list)
        assert "cursor" in data

    finally:
        client.close()


def test_kalshi_historical_market_deep():
    client = KalshiClient()
    try:
        markets = client.get_historical_markets(params={"limit": 1})

        assert markets.status_code == 200

        data = markets.json()

        assert len(data["markets"]) > 0

        market = data["markets"][0]

        assert "status" in market
        assert isinstance(market["last_price_dollars"], str)
        assert isinstance(market["ticker"], str)

    finally:
        client.close()

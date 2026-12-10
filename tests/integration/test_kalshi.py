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

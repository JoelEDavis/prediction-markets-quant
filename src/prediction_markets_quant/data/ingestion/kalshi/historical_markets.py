from prediction_markets_quant.data.vendors.kalshi.client import KalshiClient


class HistoricalMarketsIngestion:
    def __init__(self):
        self.client = KalshiClient()

    def pull_historical_markets(self):
        all_markets = []
        cursor = None

        try:
            while True:
                params = {"limit": 1000}

                if cursor:
                    params["cursor"] = cursor

                response = self.client.get_historical_markets(params=params)
                data = response.json()

                markets = data["markets"]
                cursor = data["cursor"]

                all_markets.extend(markets)

                if not cursor:
                    break

            return all_markets

        finally:
            self.client.close()

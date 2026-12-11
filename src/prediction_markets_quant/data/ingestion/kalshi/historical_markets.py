from prediction_markets_quant.data.storage.market_repository import MarketRepository
from prediction_markets_quant.data.vendors.kalshi.client import KalshiClient


class HistoricalMarketsIngestion:
    def __init__(self):
        self.client = KalshiClient()
        self.repository = MarketRepository()

    def pull_historical_markets(self):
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

                self.repository.save_markets(markets)

                if not cursor:
                    break

        finally:
            self.client.close()

from .endpoints import EXCHANGE_STATUS, HIST_CUTOFF, HIST_MARKETS, MARKETS
from .rest import KalshiREST


class KalshiClient:
    def __init__(self):
        self._rest = KalshiREST()

    def get_exchange_status(self):
        return self._rest.get(EXCHANGE_STATUS)

    def get_markets(self, limit: int = 100):
        market_request = f"{MARKETS}?limit={limit}"
        return self._rest.get(market_request)

    def get_historical_cutoff(self):
        return self._rest.get(HIST_CUTOFF)

    def get_historical_markets(self, limit: int = 100):
        hist_market_request = f"{HIST_MARKETS}?limit={limit}"
        return self._rest.get(hist_market_request)

    def close(self):
        self._rest.close()

from .endpoints import EXCHANGE_STATUS, HIST_CUTOFF, HIST_MARKETS, MARKETS
from .rest import KalshiREST


class KalshiClient:
    def __init__(self):
        self._rest = KalshiREST()

    def get_exchange_status(self):
        return self._rest.get(EXCHANGE_STATUS)

    def get_markets(self, params: dict | None = None):
        return self._rest.get(MARKETS, params)

    def get_historical_cutoff(self):
        return self._rest.get(HIST_CUTOFF)

    def get_historical_markets(self, params: dict | None = None):
        return self._rest.get(HIST_MARKETS, params)

    def close(self):
        self._rest.close()

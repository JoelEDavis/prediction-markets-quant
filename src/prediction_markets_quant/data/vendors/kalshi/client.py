from .endpoints import EXCHANGE_STATUS
from .rest import KalshiREST


class KalshiClient:
    def __init__(self):
        self._rest = KalshiREST()

    def get_exchange_status(self):
        return self._rest.get(EXCHANGE_STATUS)

    def close(self):
        return self._rest.close()

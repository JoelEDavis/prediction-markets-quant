from unittest.mock import Mock

from prediction_markets_quant.data.vendors.kalshi.client import KalshiClient
from prediction_markets_quant.data.vendors.kalshi.endpoints import EXCHANGE_STATUS


def test_kalshi_client_calls_rest():
    mock_response = Mock()
    client = KalshiClient()

    client._rest = Mock()
    client._rest.get.return_value = mock_response

    result = client.get_exchange_status()

    assert result is mock_response
    client._rest.get.assert_called_once_with(EXCHANGE_STATUS)

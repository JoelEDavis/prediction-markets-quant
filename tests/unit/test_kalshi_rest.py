from unittest.mock import Mock

from prediction_markets_quant.data.vendors.kalshi.endpoints import EXCHANGE_STATUS
from prediction_markets_quant.data.vendors.kalshi.rest import KalshiREST


def test_get_exchange_status():
    mock_response = Mock()

    rest = KalshiREST()
    rest.session.get = Mock(return_value=mock_response)

    result = rest.get(EXCHANGE_STATUS)

    assert result is mock_response
    mock_response.raise_for_status.assert_called_once()
    rest.session.get.assert_called_once_with(
        "https://external-api.kalshi.com/trade-api/v2" + EXCHANGE_STATUS,
        timeout=10,
        params=None,
    )

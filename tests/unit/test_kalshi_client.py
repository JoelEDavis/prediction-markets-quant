from unittest.mock import Mock

from prediction_markets_quant.data.vendors.kalshi.client import KalshiClient
from prediction_markets_quant.data.vendors.kalshi.endpoints import (
    EXCHANGE_STATUS,
    HIST_CUTOFF,
    HIST_MARKETS,
    MARKETS,
)


def test_kalshi_client_calls_rest():
    mock_response = Mock()
    client = KalshiClient()

    client._rest = Mock()
    client._rest.get.return_value = mock_response

    result = client.get_exchange_status()

    assert result is mock_response
    client._rest.get.assert_called_once_with(EXCHANGE_STATUS)


def test_kalshi_client_gets_markets():
    mock_response = Mock()
    client = KalshiClient()

    client._rest = Mock()
    client._rest.get.return_value = mock_response

    result = client.get_markets(params={"limit": 50})

    assert result is mock_response
    client._rest.get.assert_called_once_with(MARKETS, {"limit": 50})


def test_kalshi_client_gets_historical_cutoff():
    mock_response = Mock()
    client = KalshiClient()

    client._rest = Mock()
    client._rest.get.return_value = mock_response

    result = client.get_historical_cutoff()

    assert result is mock_response
    client._rest.get.assert_called_once_with(HIST_CUTOFF)


def test_kalshi_client_gets_historical_markets():
    mock_response = Mock()
    client = KalshiClient()

    client._rest = Mock()
    client._rest.get.return_value = mock_response

    result = client.get_historical_markets(params={"limit": 250})

    assert result is mock_response
    client._rest.get.assert_called_once_with(HIST_MARKETS, {"limit": 250})

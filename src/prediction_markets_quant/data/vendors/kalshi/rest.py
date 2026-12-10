import time

import requests


class KalshiREST:
    def __init__(
        self,
        base_url: str = "https://external-api.kalshi.com/trade-api/v2",
        timeout: float = 10,
        max_attempts: int = 5,
        backoff_factor: float = 0.5,
    ):

        self.base_url = base_url
        self.timeout = timeout
        self.max_attempts = max_attempts
        self.backoff_factor = backoff_factor

        if max_attempts <= 0:
            raise ValueError(f"Not enough attempts: {max_attempts}")
        if timeout <= 0:
            raise ValueError(f"Timeout too low: {timeout}")
        if backoff_factor < 0:
            raise ValueError(f"Backoff factor too low: {backoff_factor}")

        self.session = requests.Session()

    def get(self, endpoint: str, params: dict | None = None) -> requests.Response:
        get_url = self.base_url + endpoint
        for attempt in range(self.max_attempts):
            try:
                response = self.session.get(
                    get_url, timeout=self.timeout, params=params
                )
                response.raise_for_status()
                return response

            except requests.RequestException as exc:
                status_code = getattr(exc.response, "status_code", None)
                retryable = (
                    isinstance(exc, (requests.ConnectionError, requests.Timeout))
                    or status_code == 429
                    or (status_code is not None and status_code >= 500)
                )

                if not retryable or attempt == self.max_attempts - 1:
                    raise RuntimeError(
                        f"Request to {get_url} failed after {attempt + 1} attempt(s): {exc}"
                    ) from exc

                time.sleep(self.backoff_factor * (2**attempt))

        raise RuntimeError("Request retry loop ended without a response")

    def close(self) -> None:
        self.session.close()

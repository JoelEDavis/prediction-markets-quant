import time

import requests


class KalshiClient:
    def __init__(
        self,
        url: str,
        timeout: float = 10,
        max_attempts: int = 5,
        backoff_factor: float = 0.5,
    ):

        self.url = url
        self.timeout = timeout
        self.max_attempts = max_attempts
        self.backoff_factor = backoff_factor

        if max_attempts <= 0:
            raise ValueError(f"Not enough attempts: {max_attempts}")
        if timeout < 0:
            raise ValueError(f"Timeout too low: {timeout}")
        if backoff_factor < 0:
            raise ValueError(f"Backoff factor too low: {backoff_factor}")

    def _get(self) -> requests.Response:
        for attempt in range(self.max_attempts):
            try:
                response = requests.get(url=self.url, timeout=self.timeout)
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
                        f"Request to {self.url} failed after {attempt + 1} attempt(s): {exc}"
                    ) from exc

                time.sleep(self.backoff_factor * (2**attempt))

        raise RuntimeError("Request retry loop ended without a response")

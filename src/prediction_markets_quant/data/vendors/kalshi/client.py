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

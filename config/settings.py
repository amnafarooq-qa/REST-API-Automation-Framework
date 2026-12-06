"""API framework configuration loaded from environment variables or .env."""
from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class ApiSettings:
    base_url: str = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com").rstrip("/")
    timeout_seconds: float = float(os.getenv("API_TIMEOUT_SECONDS", "15"))
    retries: int = int(os.getenv("API_RETRIES", "2"))

    def validate(self) -> None:
        if not self.base_url.startswith(("http://", "https://")):
            raise ValueError("API_BASE_URL must be an absolute HTTP(S) URL")
        if self.timeout_seconds <= 0:
            raise ValueError("API_TIMEOUT_SECONDS must be greater than zero")
        if self.retries < 0:
            raise ValueError("API_RETRIES cannot be negative")


settings = ApiSettings()
settings.validate()

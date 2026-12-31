from dataclasses import dataclass
import os
from .errors import ConfigurationError


@dataclass(frozen=True)
class ClientConfig:
    base_url: str
    api_key: str
    auth_header_name: str
    timeout_seconds: float = 15.0

    @classmethod
    def from_env(cls) -> "ClientConfig":
        required = ("ORBISTATS_BASE_URL", "ORBISTATS_API_KEY", "ORBISTATS_AUTH_HEADER_NAME")
        missing = [name for name in required if not os.getenv(name)]
        if missing:
            raise ConfigurationError("Missing environment variables: " + ", ".join(missing))
        return cls(
            base_url=os.environ["ORBISTATS_BASE_URL"],
            api_key=os.environ["ORBISTATS_API_KEY"],
            auth_header_name=os.environ["ORBISTATS_AUTH_HEADER_NAME"],
            timeout_seconds=float(os.getenv("ORBISTATS_TIMEOUT_SECONDS", "15")),
        )

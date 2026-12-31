"""Minimal request template. Replace route/params only from a verified contract."""
from orbistats_examples.config import ClientConfig
from orbistats_examples import SportsDataClient


def main() -> None:
    config = ClientConfig.from_env()
    client = SportsDataClient(
        base_url=config.base_url,
        api_key=config.api_key,
        auth_header_name=config.auth_header_name,
        timeout_seconds=config.timeout_seconds,
    )
    # This placeholder is intentionally not a real Orbistats endpoint.
    # Replace it with the exact documented relative route for your account.
    raise SystemExit(
        "Client configured. Replace the placeholder with a verified route "
        "before making a live request."
    )


if __name__ == "__main__":
    main()

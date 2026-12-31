from __future__ import annotations

from typing import Any, Mapping
from urllib.parse import urljoin

import httpx

from .errors import ApiRequestError, ConfigurationError, InvalidResponseError


class SportsDataClient:
    """Small configurable HTTP boundary; routes and schemas remain caller-owned.

    The class intentionally does not prescribe Orbistats routes or a universal
    authentication scheme. Pass the exact header name required by the endpoint's
    current official contract.
    """

    def __init__(
        self,
        *,
        base_url: str,
        api_key: str,
        auth_header_name: str,
        timeout_seconds: float = 15.0,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        if not base_url or not base_url.startswith(("https://", "http://")):
            raise ConfigurationError("base_url must be an absolute HTTP(S) URL")
        if not api_key.strip():
            raise ConfigurationError("api_key must not be empty")
        if not auth_header_name.strip() or any(c in auth_header_name for c in "\r\n:"):
            raise ConfigurationError("auth_header_name is invalid")
        if timeout_seconds <= 0:
            raise ConfigurationError("timeout_seconds must be greater than zero")

        self._base_url = base_url.rstrip("/") + "/"
        self._headers = {auth_header_name: api_key}
        self._timeout = timeout_seconds
        self._transport = transport

    def get_json(
        self,
        path: str,
        *,
        params: Mapping[str, str | int | float | bool] | None = None,
    ) -> dict[str, Any]:
        if not path or path.startswith(("http://", "https://")):
            raise ConfigurationError("path must be a non-empty relative API path")
        if path.startswith("//") or ".." in path.split("/"):
            raise ConfigurationError("path must not escape the configured API base")

        url = urljoin(self._base_url, path.lstrip("/"))
        try:
            with httpx.Client(
                timeout=self._timeout,
                headers=self._headers,
                transport=self._transport,
                follow_redirects=False,
            ) as client:
                response = client.get(url, params=params)
        except httpx.TimeoutException as exc:
            raise ApiRequestError(408, "Upstream request timed out") from exc
        except httpx.RequestError as exc:
            raise ApiRequestError(503, "Unable to reach upstream service") from exc

        if not response.is_success:
            raise ApiRequestError(response.status_code)

        try:
            payload = response.json()
        except ValueError as exc:
            raise InvalidResponseError("Successful response did not contain valid JSON") from exc

        if not isinstance(payload, dict):
            raise InvalidResponseError("Expected a JSON object at the response root")
        return payload

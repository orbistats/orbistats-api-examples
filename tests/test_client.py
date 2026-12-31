import httpx
import pytest

from orbistats_examples import (
    ApiRequestError,
    ConfigurationError,
    InvalidResponseError,
    SportsDataClient,
)


def make_client(handler, **kwargs):
    transport = httpx.MockTransport(handler)
    return SportsDataClient(
        base_url="https://example.invalid/api/",
        api_key="synthetic-test-key",
        auth_header_name="X-Test-Key",
        transport=transport,
        **kwargs,
    )


def test_get_json_sends_configured_header_and_returns_object():
    def handler(request):
        assert request.headers["X-Test-Key"] == "synthetic-test-key"
        assert request.url.path == "/api/demo"
        assert request.url.params["limit"] == "2"
        return httpx.Response(200, json={"ok": True})

    assert make_client(handler).get_json("/demo", params={"limit": 2}) == {"ok": True}


def test_http_error_is_translated():
    client = make_client(lambda request: httpx.Response(429))
    with pytest.raises(ApiRequestError) as error:
        client.get_json("demo")
    assert error.value.status_code == 429


def test_invalid_json_is_rejected():
    client = make_client(lambda request: httpx.Response(200, text="not-json"))
    with pytest.raises(InvalidResponseError):
        client.get_json("demo")


def test_non_object_json_is_rejected():
    client = make_client(lambda request: httpx.Response(200, json=[1, 2]))
    with pytest.raises(InvalidResponseError):
        client.get_json("demo")


def test_absolute_or_traversal_path_is_rejected():
    client = make_client(lambda request: httpx.Response(200, json={}))
    with pytest.raises(ConfigurationError):
        client.get_json("https://evil.invalid/path")
    with pytest.raises(ConfigurationError):
        client.get_json("../private")


def test_invalid_configuration_is_rejected():
    with pytest.raises(ConfigurationError):
        SportsDataClient(
            base_url="file:///tmp",
            api_key="key",
            auth_header_name="X-Key",
        )

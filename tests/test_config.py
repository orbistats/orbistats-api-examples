import pytest
from orbistats_examples.config import ClientConfig
from orbistats_examples.errors import ConfigurationError


def test_from_env_requires_explicit_auth_header(monkeypatch):
    monkeypatch.setenv("ORBISTATS_BASE_URL", "https://example.invalid")
    monkeypatch.setenv("ORBISTATS_API_KEY", "synthetic")
    monkeypatch.delenv("ORBISTATS_AUTH_HEADER_NAME", raising=False)
    with pytest.raises(ConfigurationError):
        ClientConfig.from_env()


def test_from_env_reads_timeout(monkeypatch):
    monkeypatch.setenv("ORBISTATS_BASE_URL", "https://example.invalid")
    monkeypatch.setenv("ORBISTATS_API_KEY", "synthetic")
    monkeypatch.setenv("ORBISTATS_AUTH_HEADER_NAME", "X-Test-Key")
    monkeypatch.setenv("ORBISTATS_TIMEOUT_SECONDS", "7")
    assert ClientConfig.from_env().timeout_seconds == 7


import pytest
from pydantic import ValidationError

from app.core.config import Settings

def test_local_model_is_default():
    config = Settings(_env_file=None)

    assert config.model_provider == "local"
    assert config.allow_api_fallback is False


def test_api_mode_requires_api_key():
    with pytest.raises(ValidationError):
        Settings(
            _env_file=None,
            model_provider="api"
        )


def test_api_mode_accepts_api_key():
    config = Settings(
        _env_file=None,
        model_provider="api",
        api_key="test-key"
    )

    assert config.model_provider == "api"
    assert config.api_key is not None


def test_api_fallback_requires_api_key():
    with pytest.raises(ValidationError):
        Settings(
            _env_file=None,
            allow_api_fallback=True
        )

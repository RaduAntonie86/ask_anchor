
from typing import Literal

from pydantic import Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """Central application runtime configuration."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    app_name: str = "Ask Anchor"
    app_environment: str = "development"

    # Model provider configuration
    model_provider: Literal["local", "api"] = "local"

    # Local model configuration
    local_model_name: str = "llama-3.1"
    local_model_url: str = "http://localhost:1234/v1"

    # External API configuration
    api_model_name: str = "gpt-4o-mini"
    api_key: SecretStr | None = None

    # Fallback configuration
    allow_api_fallback: bool = False

    @model_validator(mode="after")
    def validate_api_configuration(self):
        if (
            self.model_provider == "api"
            or self.allow_api_fallback
        ) and self.api_key is None:
            raise ValueError(
                "An API key must be configured when API mode "
                "or API fallback is enabled."
            )

        return self


settings = Settings()

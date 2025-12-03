from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configuration for the OpenWebUI MCP server."""

    owui_base_url: str = "http://openwebui:8080"
    owui_api_key: str
    default_model: str = "gpt-5.1-codex-mini"
    codex_base_url: str = "http://codex-wrapper:8000/v1"

    model_config = SettingsConfigDict(
        env_prefix="",
        env_file=".env",
        env_ignore_empty=True,
        extra="ignore",
    )


settings = Settings()

"""toonlib Settings."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Settings for toonlib."""

    model_config = SettingsConfigDict(
        env_prefix="TOONLIB",
        env_file=".env-toonlib",
    )
    debug: bool = False

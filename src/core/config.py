import os
from enum import Enum

from pydantic import EmailStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppSettings(BaseSettings):
    APP_NAME: str = "FastAPI boilerplate"
    APP_DESCRIPTION: str | None = None
    APP_VERSION: str | None = None
    LICENSE_NAME: str | None = None
    CONTACT_NAME: str | None = None
    CONTACT_EMAIL: EmailStr | None = None


class RedisSettings(BaseSettings):
    ENABLE_REDIS: bool = True
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_USERNAME: str | None = None
    REDIS_PASSWORD: str | None = None


class RateLimiterSettings(BaseSettings):
    ENABLE_RATE_LIMITER: bool = True


class EnvironmentOption(str, Enum):
    LOCAL = "local"
    STAGING = "staging"
    PRODUCTION = "production"


class EnvironmentSettings(BaseSettings):
    ENVIRONMENT: EnvironmentOption = EnvironmentOption.LOCAL


class Settings(
    AppSettings,
    RedisSettings,
    RateLimiterSettings,
    EnvironmentSettings,
):
    model_config = SettingsConfigDict(
        env_file=os.path.join(
            os.path.dirname(os.path.realpath(__file__)), "../../.env"
        ),
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()

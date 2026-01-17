from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    ENV: str # PROD or DEV
    DB_URI: str
    
    model_config = SettingsConfigDict(env_prefix='.env', extra='ignore')

settings = Settings()

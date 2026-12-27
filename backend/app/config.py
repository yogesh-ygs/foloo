
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Foloo"
    DEBUG: bool = True

    DATABASE_URL: str = "sqlite:///./foloo.db"

    GEMINI_API_KEY: str = ""
    OPENAI_API_KEY: str = ""

    JWT_SECRET: str = "change-this-secret"
    AGENT_SIGNING_SECRET: str = "change-this-signing-secret"

    FRONTEND_URL: str = "http://localhost:5173"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env.dev", env_file_encoding="utf-8", extra="ignore"
    )

    GROQ_API_KEY: str
    GROQ_MODEL: str
    DATABASE_URL: str
    JWT_SECRET: str


settings = Settings()

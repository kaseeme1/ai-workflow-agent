from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    groq_api_key: str
    app_env: str = "development"
    allowed_origins: str = "http://localhost:5173"

    def get_origins(self) -> list[str]:
        return [origin.strip() for origin in self.allowed_origins.split(",")]

    class Config:
        env_file = ".env"


settings = Settings()

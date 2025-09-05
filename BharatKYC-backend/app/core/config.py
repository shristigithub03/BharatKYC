from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "BharatKYC"
    DATABASE_URL: str = "sqlite:///./bharatkyc.db"  # local SQLite for dev
    SECRET_KEY: str = "your-secret-key"
    DEBUG: bool = True

    class Config:
        env_file = ".env"


settings = Settings()

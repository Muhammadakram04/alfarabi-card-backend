from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440
    CHECK_IN_DEADLINE: str = "07:45"
    TIMEZONE: str = "Asia/Jakarta"

    class Config:
        env_file = ".env"

settings = Settings()
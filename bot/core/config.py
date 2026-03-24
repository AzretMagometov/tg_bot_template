from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import URL


class EnvBaseSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


class BotSettings(EnvBaseSettings):
    BOT_TOKEN: str


class CacheSettings(EnvBaseSettings):
    REDIS_HOST: str = "redis"
    REDIS_PORT: int = 6379
    REDIS_PASS: str | None = None

    @property
    def redis_url(self) -> str:
        if self.REDIS_PASS:
            return f"redis://:{self.REDIS_PASS}@{self.REDIS_HOST}:{self.REDIS_PORT}/0"
        return f"redis://{self.REDIS_HOST}:{self.REDIS_PORT}/0"


class DatabaseSettings(EnvBaseSettings):
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_USER: str = "postgres"
    DB_PASS: str | None = None
    DB_NAME: str = "postgres"

    @property
    def database_url(self) -> URL:
        return URL.create(
            drivername="postgresql+asyncpg",
            username=self.DB_USER,
            password=self.DB_PASS,
            host=self.DB_HOST,
            port=self.DB_PORT,
            database=self.DB_NAME,
        )


class ProxySettings(EnvBaseSettings):
    PROXY_HOST: str | None = None
    PROXY_PORT: int | None = None
    PROXY_LOGIN: str | None = None
    PROXY_PASSWORD: str | None = None

    @property
    def proxy(self) -> str | None:
        if not all([self.PROXY_HOST, self.PROXY_PORT, self.PROXY_LOGIN, self.PROXY_PASSWORD]):
            return None
        return f'http://{self.PROXY_LOGIN}:{self.PROXY_PASSWORD}@{self.PROXY_HOST}:{self.PROXY_PORT}'


class Settings(BotSettings, CacheSettings, DatabaseSettings, ProxySettings):
    DEBUG: bool = True
    RATE_LIMIT: int | float = 0.5
    LOG_FILE_PATH: str = "logs/bot.log"


settings = Settings()

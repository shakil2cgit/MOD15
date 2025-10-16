import redis
import logging
from functools import lru_cache
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Loads environment variables for the application."""
    redis_host: str = "localhost"
    redis_url: str | None = None # Add this for Render/production
    redis_port: int = 6379
    cache_expiration_seconds: int = 600  # 10 minutes

    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    """Returns a cached instance of the Settings."""
    return Settings()

settings = get_settings()

try:
    # Initialize Redis connection
    # Use REDIS_URL if available (for production environments like Render),
    # otherwise fall back to host/port (for local development).
    if settings.redis_url:
        redis_client = redis.from_url(settings.redis_url, decode_responses=True)
    else:
        redis_client = redis.Redis(
            host=settings.redis_host,
            port=settings.redis_port,
            db=0,
            decode_responses=True
        )

    # Check if the connection is successful
    redis_client.ping()
    logging.info("Successfully connected to Redis.")
except redis.exceptions.ConnectionError as e:
    logging.error(f"Could not connect to Redis: {e}")
    redis_client = None

def get_from_cache(key: str) -> str | None:
    return redis_client.get(key) if redis_client else None

def set_in_cache(key: str, value: str):
    if redis_client:
        redis_client.setex(key, settings.cache_expiration_seconds, value)
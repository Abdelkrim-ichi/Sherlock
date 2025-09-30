import redis
from typing import Optional
import json
from app.infrastructure.config.settings import get_settings

class RedisCacheRepository:
    def __init__(self):
        self._settings = get_settings()
        self._client = redis.Redis(
            host=self._settings.REDIS_HOST,
            port=self._settings.REDIS_PORT,
            db=self._settings.REDIS_DB
        )

    def get(self, key: str) -> Optional[dict]:
        value = self._client.get(key)
        return json.loads(value) if value else None

    def set(self, key: str, value: dict, ttl: int = 3600) -> bool:
        return self._client.set(key, json.dumps(value), ex=ttl)

    def delete(self, key: str) -> bool:
        return self._client.delete(key) > 0

    def exists(self, key: str) -> bool:
        return self._client.exists(key) == 1

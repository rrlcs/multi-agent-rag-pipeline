import json
from utils.redis_client import redis_client

CACHE_TTL = 3600  # 1 hour


def get_cache(key):
    value = redis_client.get(key)
    if value:
        return json.loads(value)
    return None


def set_cache(key, value):
    redis_client.setex(
        key,
        CACHE_TTL,
        json.dumps(value)
    )
import redis

from app.core.config import settings

r = redis.Redis(host="localhost",port=settings.redis_port, decode_responses=True)


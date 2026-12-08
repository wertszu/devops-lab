"""Хранилище заметок: Redis, если задан REDIS_URL, иначе память процесса."""
import os

import redis


class MemoryStore:
    def __init__(self):
        self.items = []

    def ping(self):
        return True

    def add(self, text):
        self.items.append(text)

    def all(self):
        return list(self.items)


class RedisStore:
    def __init__(self, url):
        self.db = redis.Redis.from_url(url, decode_responses=True, socket_timeout=2,
                                       socket_connect_timeout=2)

    def ping(self):
        return self.db.ping()

    def add(self, text):
        self.db.rpush("notes", text)

    def all(self):
        return self.db.lrange("notes", 0, -1)


def open_store():
    url = os.environ.get("REDIS_URL")
    return RedisStore(url) if url else MemoryStore()

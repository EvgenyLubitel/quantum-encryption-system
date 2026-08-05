# src/cache/redis_cache.py
import redis
import json
from datetime import timedelta
import os

class QuantumKeyCache:
    def __init__(self):
        redis_url = os.getenv('REDIS_URL', 'redis://localhost:6379')
        self.redis_client = redis.from_url(redis_url, decode_responses=True)
        self.ttl = 3600  # 1 час
    
    def save_key(self, key_id, key_data):
        """Сохранение ключа в кеш"""
        try:
            self.redis_client.setex(
                f"quantum_key:{key_id}",
                self.ttl,
                json.dumps(key_data)
            )
            return True
        except Exception as e:
            print(f"Redis save error: {e}")
            return False
    
    def get_key(self, key_id):
        """Получение ключа из кеша"""
        try:
            data = self.redis_client.get(f"quantum_key:{key_id}")
            return json.loads(data) if data else None
        except Exception as e:
            print(f"Redis get error: {e}")
            return None
    
    def delete_key(self, key_id):
        """Удаление ключа из кеша"""
        try:
            self.redis_client.delete(f"quantum_key:{key_id}")
            return True
        except Exception as e:
            print(f"Redis delete error: {e}")
            return False
    
    def get_stats(self):
        """Получение статистики кеша"""
        try:
            keys = self.redis_client.keys("quantum_key:*")
            return {
                'total_keys': len(keys),
                'memory_usage': self.redis_client.info('memory')['used_memory_human']
            }
        except Exception as e:
            return {'error': str(e)}
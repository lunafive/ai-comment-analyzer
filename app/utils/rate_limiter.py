"""
Implementación de Rate Limiting usando Token Bucket por IP
"""
import time
from collections import defaultdict
from threading import Lock

class RateLimiter:
    def __init__(self, max_requests: int = 10, period_seconds: int = 60):
        self.max_requests = max_requests
        self.period_seconds = period_seconds
        self.buckets = defaultdict(lambda: {"tokens": max_requests, "last_refill": time.time()})
        self.lock = Lock()
    
    def allow_request(self, client_id: str) -> bool:
        """
        Verifica si el cliente puede realizar una petición.
        Implementa Token Bucket con refill continuo.
        """
        with self.lock:
            now = time.time()
            bucket = self.buckets[client_id]
            
            # Refill tokens basado en tiempo transcurrido
            elapsed = now - bucket["last_refill"]
            new_tokens = elapsed * (self.max_requests / self.period_seconds)
            bucket["tokens"] = min(self.max_requests, bucket["tokens"] + new_tokens)
            bucket["last_refill"] = now
            
            if bucket["tokens"] >= 1:
                bucket["tokens"] -= 1
                return True
            return False
    
    def get_metrics(self) -> dict:
        """Retorna métricas actuales (para monitoreo)"""
        with self.lock:
            return {
                "active_clients": len(self.buckets),
                "max_requests_per_period": self.max_requests,
                "period_seconds": self.period_seconds
            }
# src/monitoring/metrics.py
from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST
from fastapi import Response
import time

# Метрики
encrypt_requests_total = Counter('quantum_encrypt_requests_total', 'Total encrypt requests')
encrypt_errors_total = Counter('quantum_encrypt_errors_total', 'Total encrypt errors')
decrypt_requests_total = Counter('quantum_decrypt_requests_total', 'Total decrypt requests')
eve_detections_total = Counter('quantum_eve_detections_total', 'Total Eve detections')

encrypt_duration = Histogram(
    'quantum_encrypt_duration_seconds',
    'Encrypt request duration',
    buckets=[0.1, 0.5, 1.0, 2.0, 5.0, 10.0]
)

qber_gauge = Gauge('quantum_qber', 'Current QBER value')
key_length_gauge = Gauge('quantum_key_length', 'Generated key length')
active_keys_gauge = Gauge('quantum_active_keys', 'Number of active keys in cache')

def track_encrypt_start():
    encrypt_requests_total.inc()
    return time.time()

def track_encrypt_end(start_time, qber, key_length):
    encrypt_duration.observe(time.time() - start_time)
    if qber is not None:
        qber_gauge.set(qber)
    if key_length is not None:
        key_length_gauge.set(key_length)

def track_eve_detection():
    eve_detections_total.inc()

async def metrics_endpoint():
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)
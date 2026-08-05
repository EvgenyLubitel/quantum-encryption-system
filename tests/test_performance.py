# tests/test_performance.py
import unittest
import time
from src.quantum.bb84 import BB84Protocol

class TestPerformance(unittest.TestCase):
    
    def test_key_generation_speed(self):
        """Скорость генерации ключа"""
        protocol = BB84Protocol(n_bits=1000)
        
        start = time.time()
        key, qber = protocol.run_protocol(eve_present=False)
        duration = time.time() - start
        
        self.assertLess(duration, 1.0, f"Генерация заняла {duration:.2f}с")
        print(f"✅ Генерация 1000 бит за {duration:.3f}с")
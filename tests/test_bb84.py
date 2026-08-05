# tests/test_bb84.py
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
from src.quantum.bb84 import BB84Protocol

class TestBB84(unittest.TestCase):
    
    def setUp(self):
        """Подготовка перед каждым тестом"""
        self.protocol = BB84Protocol(n_bits=100)
    
    def test_key_generation(self):
        """Тест 1: Генерация ключа"""
        key, qber = self.protocol.run_protocol(eve_present=False)
        
        self.assertGreater(len(key), 0, "Ключ должен быть не пустым")
        self.assertLess(qber, 0.08, f"QBER {qber} должен быть < 8%")
        
        print(f"✅ Ключ сгенерирован: {len(key)} бит, QBER: {qber:.2%}")
    
    def test_eve_detection(self):
        """Тест 2: Обнаружение Евы"""
        key, qber = self.protocol.run_protocol(eve_present=True, eve_intercept_rate=0.15)
        
        self.assertGreater(qber, 0.08, f"QBER {qber} должен быть > 8% при Еве")
        self.assertGreater(len(key), 0, "Ключ должен генерироваться даже при Еве")
        
        print(f"✅ Ева обнаружена! QBER: {qber:.2%} > 8%")
    
    def test_key_consistency(self):
        """Тест 3: Консистентность ключа"""
        results = []
        for i in range(5):
            key, qber = self.protocol.run_protocol(eve_present=False)
            results.append(len(key))
        
        avg_length = sum(results) / len(results)
        for length in results:
            self.assertAlmostEqual(length, avg_length, delta=10)
        
        print(f"✅ Ключи стабильны: средняя длина {avg_length:.0f} бит")
    
    def test_random_bases(self):
        """Тест 4: Генерация случайных базисов"""
        bases1 = self.protocol.generate_random_bases(100)
        bases2 = self.protocol.generate_random_bases(100)
        
        self.assertNotEqual(bases1, bases2, "Базисы должны быть разными")
        for b in bases1:
            self.assertIn(b, [0, 1], "Базис должен быть 0 или 1")
        
        print(f"✅ Базисы случайны: {len(bases1)} бит, {sum(bases1)} единиц")
    
    def test_qber_calculation(self):
        """Тест 5: Расчет QBER"""
        key1 = [1, 0, 1, 0, 1, 0]
        key2 = [1, 1, 1, 0, 0, 0]
        
        errors = sum(1 for a, b in zip(key1, key2) if a != b)
        expected_qber = errors / len(key1)
        
        qber = self.protocol.calculate_qber(key1, key2)
        
        self.assertEqual(qber, expected_qber, f"Ожидалось {expected_qber}, получено {qber}")
        
        print(f"✅ QBER расчет корректен: {qber:.2%}")
    
    def test_qber_with_empty_keys(self):
        """Тест 6: QBER с пустыми ключами"""
        # Пустые ключи — QBER = 0 (нет данных для сравнения)
        qber = self.protocol.calculate_qber([], [])
        self.assertEqual(qber, 0.0, "Пустые ключи должны давать QBER = 0.0")
        
        # Ключи разной длины — QBER = 1.0 (100% ошибок)
        qber = self.protocol.calculate_qber([1, 0], [1])
        self.assertEqual(qber, 1.0, "Ключи разной длины должны давать QBER = 1.0")
        
        print(f"✅ Обработка пустых ключей корректна")

if __name__ == '__main__':
    unittest.main()
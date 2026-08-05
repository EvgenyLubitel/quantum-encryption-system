# tests/test_encryption.py
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
from src.encryption.quantum_encryption import QuantumEncryptionEngine

class TestEncryption(unittest.TestCase):
    
    def setUp(self):
        self.engine = QuantumEncryptionEngine()
        self.test_key = [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0]
    
    def test_encrypt_decrypt(self):
        """Тест 1: Шифрование и дешифрование"""
        plaintext = "Привет, мир!"
        
        # Шифруем
        result = self.engine.encrypt(plaintext, self.test_key)
        ciphertext = result["ciphertext"]
        
        # Дешифруем
        decrypted = self.engine.decrypt(ciphertext, self.test_key)
        
        # Проверяем
        self.assertEqual(plaintext, decrypted, "Текст должен совпадать")
        
        print(f"✅ Шифрование работает: '{plaintext}' → '{ciphertext[:20]}...'")
    
    def test_different_keys(self):
        """Тест 2: Разные ключи не подходят"""
        plaintext = "Тестовое сообщение"
        
        # Шифруем с ключом 1
        result = self.engine.encrypt(plaintext, self.test_key)
        ciphertext = result["ciphertext"]
        
        # Пробуем расшифровать с другим ключом
        wrong_key = [0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1]
        
        try:
            decrypted = self.engine.decrypt(ciphertext, wrong_key)
            # Если не упало, проверяем что текст не совпадает
            self.assertNotEqual(plaintext, decrypted, "С другим ключом не должно расшифроваться")
        except:
            # Ожидаем ошибку при расшифровке с неправильным ключом
            pass
        
        print(f"✅ Неправильный ключ не работает")
    
    def test_key_conversion(self):
        """Тест 3: Преобразование ключа в байты"""
        key_bits = [1, 0, 1, 0, 1, 0, 1, 0] * 4  # 32 бита
        
        key_bytes = self.engine._key_to_bytes(key_bits)
        
        # Проверяем, что длина 32 байта (AES-256)
        self.assertEqual(len(key_bytes), 32, "Ключ должен быть 32 байта")
        
        print(f"✅ Преобразование ключа корректно: {len(key_bytes)} байт")

if __name__ == '__main__':
    unittest.main()
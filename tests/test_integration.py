# tests/test_integration.py
import unittest
from fastapi.testclient import TestClient
from src.main import app

class TestIntegration(unittest.TestCase):
    
    def test_full_flow(self):
        """Полный цикл: шифрование → дешифрование"""
        client = TestClient(app)
        
        # 1. Шифруем
        encrypt_response = client.post("/api/encrypt", json={
            "plaintext": "Интеграционный тест",
            "key_length": 100
        })
        data = encrypt_response.json()
        
        # 2. Расшифровываем
        decrypt_response = client.post("/api/decrypt", json={
            "ciphertext": data["ciphertext"],
            "key_id": data["key_id"]
        })
        
        # 3. Проверяем
        self.assertEqual(decrypt_response.json()["plaintext"], "Интеграционный тест")
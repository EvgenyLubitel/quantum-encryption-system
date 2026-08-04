"""
Квантовое шифрование на основе ключа BB84
"""
import base64
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding

class QuantumEncryptionEngine:
    def __init__(self):
        self.backend = default_backend()
    
    def _key_to_bytes(self, key_bits):
        """
        Преобразование битового ключа в байтовый формат для AES
        """
        # Преобразуем биты в строку
        key_str = ''.join(str(bit) for bit in key_bits)
        
        # Дополняем до длины, кратной 8
        while len(key_str) % 8 != 0:
            key_str += '0'
        
        # Преобразуем в байты
        key_bytes = int(key_str, 2).to_bytes(len(key_str) // 8, byteorder='big')
        
        # Если ключ слишком короткий, хешируем его
        if len(key_bytes) < 32:
            hash_obj = hashlib.sha256(key_bytes)
            key_bytes = hash_obj.digest()
        elif len(key_bytes) > 32:
            # Если слишком длинный, обрезаем до 32 байт (AES-256)
            key_bytes = key_bytes[:32]
        
        return key_bytes
    
    def encrypt(self, plaintext: str, key_bits: list) -> dict:
        """
        Шифрование текста с использованием квантового ключа
        
        Args:
            plaintext: текст для шифрования
            key_bits: квантовый ключ (список битов)
        
        Returns:
            dict: {'ciphertext': зашифрованный текст (base64)}
        """
        # Преобразуем ключ в байты
        key_bytes = self._key_to_bytes(key_bits)
        
        # Генерируем IV
        iv = b'\x00' * 16  # В реальности используем случайный IV
        
        # Создаем шифр AES в режиме CBC
        cipher = Cipher(algorithms.AES(key_bytes), modes.CBC(iv), backend=self.backend)
        encryptor = cipher.encryptor()
        
        # Добавляем паддинг
        padder = padding.PKCS7(128).padder()
        padded_data = padder.update(plaintext.encode('utf-8')) + padder.finalize()
        
        # Шифруем
        ciphertext = encryptor.update(padded_data) + encryptor.finalize()
        
        # Кодируем в base64
        ciphertext_b64 = base64.b64encode(ciphertext).decode('utf-8')
        
        return {
            'ciphertext': ciphertext_b64,
            'iv': base64.b64encode(iv).decode('utf-8')
        }
    
    def decrypt(self, ciphertext_b64: str, key_bits: list) -> str:
        """
        Расшифрование текста
        
        Args:
            ciphertext_b64: зашифрованный текст (base64)
            key_bits: квантовый ключ (список битов)
        
        Returns:
            str: расшифрованный текст
        """
        # Преобразуем ключ в байты
        key_bytes = self._key_to_bytes(key_bits)
        
        # Декодируем ciphertext
        ciphertext = base64.b64decode(ciphertext_b64)
        
        # Используем фиксированный IV (в реальности храним вместе с ciphertext)
        iv = b'\x00' * 16
        
        # Создаем дешифратор
        cipher = Cipher(algorithms.AES(key_bytes), modes.CBC(iv), backend=self.backend)
        decryptor = cipher.decryptor()
        
        # Расшифровываем
        decrypted_padded = decryptor.update(ciphertext) + decryptor.finalize()
        
        # Убираем паддинг
        unpadder = padding.PKCS7(128).unpadder()
        plaintext_bytes = unpadder.update(decrypted_padded) + unpadder.finalize()
        
        return plaintext_bytes.decode('utf-8')
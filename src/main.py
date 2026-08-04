"""
Квантовая система шифрования на основе протокола BB84
"""
import sys
import os

# Добавляем текущую папку в путь
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import time
from datetime import datetime

# Импорты наших модулей
from quantum.bb84 import BB84Protocol
from encryption.quantum_encryption import QuantumEncryptionEngine

# Модели запросов
class EncryptionRequest(BaseModel):
    plaintext: str
    use_real_quantum: bool = False
    key_length: int = 100

class DecryptionRequest(BaseModel):
    ciphertext: str
    key_id: str

# Создаем приложение
app = FastAPI(title="Квантовая система шифрования", version="1.0.0")

# Настройка CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Создаем папки
os.makedirs("results", exist_ok=True)
os.makedirs("static", exist_ok=True)

# Монтируем статику
app.mount("/results", StaticFiles(directory="results"), name="results")

# Хранилище ключей
key_storage = {}

# ==================== ЭНДПОИНТЫ ====================

@app.get("/")
async def root():
    """Главная страница"""
    return FileResponse("static/index.html")

@app.get("/api/health")
async def health_check():
    """Проверка статуса системы"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }

@app.post("/api/encrypt")
async def encrypt(request: EncryptionRequest):
    """Шифрование текста с использованием квантового ключа"""
    try:
        # Генерируем квантовый ключ
        bb84 = BB84Protocol(n_bits=request.key_length)
        quantum_key, qber = bb84.run_protocol(eve_present=False)
        
        # Шифруем
        engine = QuantumEncryptionEngine()
        result = engine.encrypt(request.plaintext, quantum_key)
        
        # Сохраняем ключ
        key_id = f"key_{int(time.time())}"
        key_storage[key_id] = {
            "key": quantum_key,
            "qber": qber,
            "timestamp": datetime.now().isoformat()
        }
        
        return {
            "status": "success",
            "key_id": key_id,
            "ciphertext": result["ciphertext"],
            "key_length": len(quantum_key),
            "qber": qber,
            "is_secure": qber < 0.08,
            "message": "✅ Ключ безопасен" if qber < 0.08 else "⚠️ Ключ скомпрометирован"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/decrypt")
async def decrypt(request: DecryptionRequest):
    """Расшифрование текста"""
    try:
        if request.key_id not in key_storage:
            raise HTTPException(status_code=404, detail="Ключ не найден")
        
        key_data = key_storage[request.key_id]
        engine = QuantumEncryptionEngine()
        plaintext = engine.decrypt(request.ciphertext, key_data["key"])
        
        return {
            "status": "success",
            "plaintext": plaintext,
            "key_id": request.key_id
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/detect_eve")
async def detect_eve(request: EncryptionRequest):
    """Запуск протокола с возможностью перехвата Евой"""
    try:
        # Генерируем ключ с Евой
        bb84 = BB84Protocol(n_bits=request.key_length)
        quantum_key, qber = bb84.run_protocol(eve_present=True, eve_intercept_rate=0.15)
        
        is_secure = qber < 0.08
        
        return {
            "status": "success",
            "key_length": len(quantum_key),
            "qber": qber,
            "is_secure": is_secure,
            "eve_detected": not is_secure,
            "message": "✅ Ключ безопасен" if is_secure else "❌ Ева обнаружена! Ключ скомпрометирован!"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/visualize")
async def visualize_key(request: EncryptionRequest):
    """Визуализация квантового ключа"""
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        import seaborn as sns
        import numpy as np
        from collections import Counter
        
        # Генерируем ключ
        bb84 = BB84Protocol(n_bits=request.key_length * 2)
        quantum_key, qber = bb84.run_protocol(eve_present=False)
        
        # Создаем визуализацию
        fig, axes = plt.subplots(2, 2, figsize=(12, 10))
        
        # 1. Распределение битов
        bit_counts = Counter(quantum_key)
        axes[0, 0].bar(['0', '1'], [bit_counts.get(0, 0), bit_counts.get(1, 0)], 
                       color=['#3b82f6', '#8b5cf6'])
        axes[0, 0].set_title('Распределение битов ключа', fontsize=12, fontweight='bold')
        axes[0, 0].set_ylabel('Количество')
        axes[0, 0].grid(True, alpha=0.3)
        
        # 2. Горячая карта
        if len(quantum_key) >= 64:
            key_matrix = np.array(quantum_key[:64]).reshape(8, 8)
            sns.heatmap(key_matrix, annot=True, fmt='d', cmap='Blues', 
                       cbar=False, ax=axes[0, 1])
            axes[0, 1].set_title('Горячая карта ключа (8x8)', fontsize=12, fontweight='bold')
        
        # 3. Вероятности
        probs = [bit_counts.get(0, 0) / len(quantum_key), 
                bit_counts.get(1, 0) / len(quantum_key)]
        axes[1, 0].bar(['0', '1'], probs, color=['#22c55e', '#ef4444'])
        axes[1, 0].axhline(y=0.5, color='r', linestyle='--', label='Идеальное')
        axes[1, 0].set_title('Вероятность появления битов', fontsize=12, fontweight='bold')
        axes[1, 0].set_ylabel('Вероятность')
        axes[1, 0].legend()
        axes[1, 0].grid(True, alpha=0.3)
        
        # 4. Длина ключа
        lengths = [len(quantum_key) - i * 2 for i in range(min(10, len(quantum_key)))]
        axes[1, 1].plot(range(1, len(lengths) + 1), lengths, marker='o', 
                       color='#4f46e5', linewidth=2)
        axes[1, 1].set_title('Динамика длины ключа', fontsize=12, fontweight='bold')
        axes[1, 1].set_xlabel('Итерация')
        axes[1, 1].set_ylabel('Длина ключа (бит)')
        axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        viz_path = 'results/visualization.png'
        plt.savefig(viz_path, dpi=150, bbox_inches='tight')
        plt.close()
        
        return {
            "status": "success",
            "visualization": viz_path,
            "key_length": len(quantum_key),
            "qber": qber,
            "bit_distribution": {
                "0": bit_counts.get(0, 0),
                "1": bit_counts.get(1, 0)
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    print("=" * 50)
    print("🚀 ЗАПУСК КВАНТОВОЙ СИСТЕМЫ ШИФРОВАНИЯ")
    print("=" * 50)
    print("📊 Протокол: BB84")
    print("🔐 Безопасность: Квантовое распределение ключей")
    print("🌐 Сервер: http://localhost:8000")
    print("=" * 50)
    uvicorn.run(app, host="0.0.0.0", port=8000)
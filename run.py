# run.py - сохраните в корневой папке
import sys
import os

# Добавляем src в путь
src_path = os.path.join(os.path.dirname(__file__), 'src')
sys.path.insert(0, src_path)

if __name__ == "__main__":
    try:
        from src.main import app
        import uvicorn
        
        print("=" * 50)
        print("🚀 ЗАПУСК КВАНТОВОЙ СИСТЕМЫ ШИФРОВАНИЯ")
        print("=" * 50)
        print("📊 Протокол: BB84")
        print("🔐 Безопасность: Квантовое распределение ключей")
        print("🌐 Сервер: http://localhost:8000")
        print("=" * 50)
        print()
        
        uvicorn.run(app, host="0.0.0.0", port=8000)
    except ImportError as e:
        print(f"❌ Ошибка импорта: {e}")
        print("\nПроверьте наличие файлов:")
        print("  ✅ src/__init__.py")
        print("  ✅ src/quantum/__init__.py")
        print("  ✅ src/encryption/__init__.py")
        print("  ✅ src/main.py")
        print("  ✅ src/quantum/bb84.py")
        print("  ✅ src/encryption/quantum_encryption.py")
        print("  ✅ static/index.html")
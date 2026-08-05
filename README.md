# 🔐 Quantum Encryption System

<div align="center">

**Гибридная система квантового шифрования на основе протокола BB84**

[![Python](https://img.shields.io/badge/Python-3.8+-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.0-green)](https://fastapi.tiangolo.com/)
[![AES-256](https://img.shields.io/badge/AES-256-purple)](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard)
[![Tests](https://img.shields.io/badge/Tests-9%2F9-success)](https://github.com/EvgenyLubitel/quantum-encryption-system/actions)
[![License](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue)](https://www.docker.com/)

</div>

---

## 📖 О проекте

Этот проект реализует **гибридную систему квантового шифрования**, объединяющую:

- **Квантовое распределение ключей (QKD)** по протоколу **BB84**
- **Классическое шифрование** с использованием **AES-256**
- **Обнаружение перехвата** через анализ **QBER (Quantum Bit Error Rate)**
- **Визуализацию** ключей и статистики
- **Веб-интерфейс** на FastAPI
- **Масштабируемую архитектуру** с Docker, Redis, PostgreSQL

Система готова к интеграции с реальными квантовыми компьютерами (IBM Quantum).

---

## 🎯 Ключевые возможности

| Функция | Описание | Статус |
|---------|----------|--------|
| 🔑 Генерация квантового ключа | Протокол BB84 с симуляцией квантовых состояний | ✅ |
| 🔐 Шифрование AES-256 | Шифрование текста с использованием квантового ключа | ✅ |
| 🕵️ Обнаружение Евы | Анализ QBER с порогом 8% | ✅ |
| 📊 Визуализация | Графики распределения ключа и тепловые карты | ✅ |
| 🌐 Веб-интерфейс | Интуитивный интерфейс на FastAPI | ✅ |
| 🐳 Docker | Контейнеризация и оркестрация | ✅ |
| 💾 Redis | Кеширование ключей | ✅ |
| 🗄️ PostgreSQL | Персистентное хранение | ✅ |
| 📈 Prometheus | Мониторинг метрик | ✅ |
| 🧪 Тестирование | 9 тестов, 100% прохождение | ✅ |

---

## 🧠 Как это работает

### Протокол BB84 в 4 шага:

### QBER пороги:

| QBER | Статус |
|------|--------|
| < 3% | 🔥 Отлично |
| < 5% | ✅ Хорошо |
| < 8% | ✅ Безопасно |
| > 8% | 🚨 Ева обнаружена! |

---

## 🚀 Быстрый старт

### Вариант 1: Локальный запуск

```bash
# Клонирование
git clone https://github.com/EvgenyLubitel/quantum-encryption-system.git
cd quantum-encryption-system

# Установка зависимостей
python -m venv venv
venv\Scripts\activate  # Windows
# или
source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt

# Запуск
python run.py

# Откройте в браузере
http://localhost:8000

quantum-encryption-system/
├── .github/
│   └── workflows/
│       └── test.yml          # CI/CD автоматическое тестирование
├── src/
│   ├── cache/
│   │   ├── __init__.py
│   │   └── redis_cache.py    # Redis кеширование ключей
│   ├── database/
│   │   ├── __init__.py
│   │   └── models.py         # PostgreSQL модели
│   ├── monitoring/
│   │   ├── __init__.py
│   │   └── metrics.py        # Prometheus метрики
│   ├── encryption/
│   │   └── quantum_encryption.py  # AES-256 шифрование
│   ├── quantum/
│   │   └── bb84.py           # Протокол BB84
│   └── main.py               # FastAPI приложение
├── static/
│   └── index.html            # Веб-интерфейс
├── tests/
│   ├── test_bb84.py          # Тесты BB84 (6 тестов)
│   └── test_encryption.py    # Тесты шифрования (3 теста)
├── results/
│   └── *.png                 # Сгенерированные графики
├── nginx/
│   └── nginx.conf            # NGINX конфигурация
├── Dockerfile
├── docker-compose.yml
├── prometheus.yml
├── requirements.txt
├── run.py
├── test_manual.py            # Ручное тестирование
└── README.md

 Технологический стек
Категория	Технологии
Backend	Python 3.8+, FastAPI, Uvicorn
Квантовые технологии	BB84 Protocol, QKD, QBER Analysis
Шифрование	AES-256, Cryptography
Базы данных	PostgreSQL, SQLAlchemy, Redis
Мониторинг	Prometheus, Grafana
Контейнеризация	Docker, Docker Compose
Веб-сервер	NGINX
Визуализация	Matplotlib, Seaborn
Тестирование	unittest, pytest

Планы развития
☑ Реализация протокола BB84
☑ Шифрование AES-256
☑ Обнаружение Евы через QBER
☑ Веб-интерфейс
☑ Визуализация ключей
☑ Docker контейнеризация
☑ Redis кеширование
☑ PostgreSQL хранение
☑ Prometheus мониторинг


Тестирование (9/9)
□ Интеграция с IBM Quantum (Qiskit)
□ Шифрование файлов
□ API для внешних систем
□ Kubernetes оркестрация
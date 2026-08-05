# Dockerfile
FROM python:3.9-slim

# Установка рабочей директории
WORKDIR /app

# Копирование зависимостей
COPY requirements.txt .

# Установка зависимостей
RUN pip install --no-cache-dir -r requirements.txt

# Копирование всего проекта
COPY . .

# Создание папки для результатов
RUN mkdir -p /app/results

# Открываем порт
EXPOSE 8000

# Запуск
CMD ["python", "run.py"]
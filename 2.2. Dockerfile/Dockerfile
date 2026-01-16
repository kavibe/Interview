# 1. Базовый образ с Python
FROM python:3.8.5

# 2. Устанавливаем рабочую директорию в контейнере
WORKDIR /app

# 3. Копируем файл с зависимостями
COPY requirements.txt .

# 4. Устанавливаем зависимости Python
RUN pip install --no-cache-dir -r requirements.txt

# 5. Копируем остальные файлы проекта
COPY *.py .
COPY *.json .

# 6. Указываем команду для запуска по умолчанию
CMD ["python", "category-analysis.py"]
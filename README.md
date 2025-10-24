# devsecops-kt6-containerization
DevSecOps KT6 - Создание Docker образа для Python приложения

# DevSecOps KT6 - Контейнеризация приложения

## 📋 Описание задания
Создание Docker образа для Python Flask приложения и управление контейнерами.

## 🎯 Цели
- Освоить базовые операции по созданию образов Docker
- Научиться управлять контейнерами на локальном хосте
- Реализовать простое веб-приложение на Python/Flask

## 🛠 Технологии
- Python 3.9
- Flask
- Docker
- Docker Compose

## 🚀 Быстрый старт

### Предварительные требования
- Docker Desktop
- Docker Compose

### Запуск приложения
```bash
# Клонировать репозиторий
git clone https://github.com/Barakhoev/devsecops-kt6-containerization.git
cd devsecops-kt6-containerization/my-python-app

# Запуск с Docker
docker build -t my-python-app .
docker run -d -p 5000:5000 --name python-container my-python-app

# Или через Docker Compose
docker-compose up -d

# Приложение доступно по http://localhost:5000

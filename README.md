# Document Search Service

Сервис представляет собой простой полнотекстовый поисковик документов.

## Стек технологий

- Python 3.13
- FastAPI
- PostgreSQL
- Elasticsearch 8
- SQLAlchemy (Async)
- Docker & Docker Compose
- Pytest

---

# Возможности

- Поиск документов по тексту через Elasticsearch.
- Возвращает первые 20 найденных документов.
- Документы сортируются по дате создания.
- Удаление документа одновременно из PostgreSQL и Elasticsearch.
- Интеграционные тесты.
- Полностью асинхронная реализация.

---

# Структура проекта

```
.
├── app/
│   ├── api/              # API роуты
│   ├── database.py       # Подключение к PostgreSQL
│   ├── elastic.py        # Elasticsearch клиент
│   ├── models.py         # SQLAlchemy модели
│   ├── schemas.py        # Pydantic схемы
│   ├── services/         # Бизнес логика
│   ├── tests/            # Интеграционные тесты
│   └── main.py
│
├── data/                 # CSV с документами
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── .env
├── .env.test
└── README.md
```

---

# Архитектура

Документы хранятся в PostgreSQL.

Для полнотекстового поиска используется Elasticsearch.

При поиске:

```
Client
   │
   ▼
FastAPI
   │
   ▼
Elasticsearch
   │
получаем id документов
   │
   ▼
PostgreSQL
   │
получаем полные данные
   │
   ▼
Ответ пользователю
```

Удаление происходит одновременно из PostgreSQL и Elasticsearch.

---

# Требования

Перед запуском необходимо установить

- Docker
- Docker Compose

Проверить установку:

```bash
docker --version
docker compose version
```

---

# Запуск проекта

## 1. Клонировать репозиторий

```bash
git clone https://github.com/Kiyamov-Ayrat/fastapi_elasticsearch_search

cd fastapi_elasticsearch_search
```

---

## 2. Создать файл .env

В корне проекта создать файл

```
.env
```

со следующим содержимым

```env
DEBUG=true

DATABASE_URL=postgresql+asyncpg://user:password@postgres:5432/document_db

ELASTICSEARCH_ENDPOINT=http://elasticsearch:9200

ELASTICSEARCH_API_KEY=

ES_INDEX=posts
```

---

## 3. Собрать контейнеры

```bash
docker compose build
```

---

## 4. Запустить проект

```bash
docker compose up
```

или

```bash
docker compose up -d
```

Будут запущены три контейнера

- PostgreSQL
- Elasticsearch
- FastAPI

Проверить:

```bash
docker ps
```

Должно быть примерно

```
document-search-postgres
document-search-es
document-search-app
```

---

# Загрузка данных

При первом запуске приложение автоматически
1. Создает таблицы в PostgreSQL.
2. Проверяет существование индекса Elasticsearch и создает его при необходимости.
3. Загружает документы из `data/posts.csv` в PostgreSQL.
4. Индексирует документы в Elasticsearch.

Повторный запуск приложения не приводит к повторной загрузке данных - перед импортом проверяется, содержит ли база данных документы.
---

# Документация API

Swagger доступен по адресу

```
http://localhost:8000/docs
```

OpenAPI

```
http://localhost:8000/openapi.json
```

---

# API

## Поиск документов

POST

```
/search
```

Пример запроса

```json
{
  "query": "новости"
}
```

Пример ответа

```json
{
  "results": [
    {
      "id": "123",
      "text": "...",
      "rubrics": [
        "VK"
      ],
      "created_date": "2023-02-01T14:30:00"
    }
  ]
}
```

---

## Удаление документа

DELETE

```
/documents/{id}
```

Пример

```
DELETE /documents/123
```

Ответ

```
204 No Content
```

Если документа нет

```
404 Not Found
```

---

# Запуск тестов

Перед запуском необходимо, чтобы PostgreSQL и Elasticsearch были доступны.

Запуск

```bash
pytest
```

или

```bash
pytest -v
```

Используется файл

```
.env.test
```

---

# Docker

Запуск

```bash
docker compose up --build
```

Остановка

```bash
docker compose down
```

Удалить тома

```bash
docker compose down -v
```

---

# Используемые порты

| Сервис | Порт |
|---------|------|
| FastAPI | 8000 |
| PostgreSQL | 5432 |
| Elasticsearch | 9200 |

---

# Переменные окружения

| Переменная | Описание |
|------------|----------|
| DATABASE_URL | Подключение к PostgreSQL |
| ELASTICSEARCH_ENDPOINT | URL Elasticsearch |
| ELASTICSEARCH_API_KEY | API Key (не используется локально) |
| ES_INDEX | Название индекса |
| DEBUG | Режим приложения |

---

# Используемые контейнеры

- document-search-app
- document-search-postgres
- document-search-es

---

# Основные зависимости

- FastAPI
- SQLAlchemy Async
- AsyncPG
- Elasticsearch Async Client
- Pytest
- HTTPX

# Проект ФСТР: REST API для мобильного приложения (Спринт 1-2)

### Описание
Данный API предназначен для федерации спортивного туризма России (ФСТР). Он позволяет туристам отправлять данные о пройденных горных перевалах через мобильное приложение для внесения в общую базу данных.

**Статус проекта в облаке:** [Live на Render](https://fstr-pereval-project.onrender.com/docs)

---

## 🛠 Технологии
* **Python 3.13**
* **FastAPI** (фреймворк для API)
* **PostgreSQL** (база данных)
* **SQLAlchemy** (ORM для работы с БД)
* **Pydantic** (валидация данных)
* **Render** (хостинг)

---

## 🚀 Реализованные методы (Спринт 2)

| Метод | Путь | Описание |
| :--- | :--- | :--- |
| **POST** | `/submitData` | Отправка новой записи о перевале. |
| **GET** | `/submitData/{id}` | Получение полной информации о перевале по его ID. |
| **GET** | `/submitData/?user__email=<email>` | Список всех перевалов, отправленных пользователем. |
| **PATCH** | `/submitData/{id}` | Редактирование записи (только в статусе `new`, без смены данных автора). |

---

## ⚙️ Настройка и запуск локально

1. Клонируйте репозиторий:
   ```bash
   git clone [https://github.com/VandaykAgata/fstr_pereval_project.git](https://github.com/VandaykAgata/fstr_pereval_project.git)
Создайте файл .env и укажите данные базы данных: DATABASE_URL=postgresql://user:pass@localhost:5432/dbname

Установите зависимости:

Bash

pip install -r requirements.txt
Запустите сервер:

Bash

uvicorn main:app --reload
🏗 Структура базы данных
База данных переработана для нормализации и включает таблицы:

Users (данные туриста)

Coords (координаты)

Levels (сложность по сезонам)

Images (фотографии перевалов)

Perevals (основная информация и статус модерации)

🔐 Безопасность (Дополнительно)
Реализована логика проверки надежности паролей (валидация длины, спецсимволов и проверка по словарю типичных паролей).

## 📝 Примеры запросов (с хостинга)

### 1. Получение записи по ID
Вы можете проверить работу API прямо из терминала:
curl -X 'GET' '[https://fstr-pereval-project.onrender.com/submitData/1](https://fstr-pereval-project.onrender.com/submitData/1)' -H 'accept: application/json'

### 2. Получение списка по Email

curl -X 'GET' '[https://fstr-pereval-project.onrender.com/submitData/?user__email=agatha@example.com](https://fstr-pereval-project.onrender.com/submitData/?user__email=agatha@example.com)' -H 'accept: application/json'
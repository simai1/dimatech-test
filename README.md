# Запуск проекта

## Требования
- Python 3.10+
- Docker и Docker Compose (для запуска в контейнерах)
- PostgreSQL (для запуска без Docker)

## 1. Запуск без Docker

```bash
# Клонировать репозиторий, перейти в папку
python -m venv venv
source venv/bin/activate  # или venv\Scripts\activate
pip install -r requirements.txt

# Настроить .env (скопировать .env.example и указать нужные параметры)
alembic upgrade head

py main.py
```
Приложение будет доступно на http://localhost:3000
Документация Swagger будет доступна на http://localhost:3000/docs

## 2. Запуск с Docker Compose

``` bash
# Настроить .env (скопировать .env.example и указать нужные параметры, в т.ч. DB_HOST=db)
docker compose up -d --build
```
Приложение будет доступно на http://localhost:3000
Документация Swagger будет доступна на http://localhost:3000/docs

## 3. Учётные данные по умолчанию
| Роль          | Email                | Пароль       |
|---------------|----------------------|--------------|
| Пользователь  | user@example.com     | Test123!@    |
| Администратор | admin@example.com    | Admin123!@   |

## 4. Дополнительно
В целях тестирования был создан метод `/webhook/generate-signature`, который по правилам из ТЗ генерирует `signature`
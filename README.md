# chat-gpt-tg-bot

Telegram-бот на `aiogram` 3.x, который отвечает на сообщения пользователей через OpenAI Chat Completions API и хранит историю диалога в PostgreSQL. Есть админ-панель с простой статистикой и рассылкой.

## Возможности

- `/start` — регистрация пользователя, приветствие.
- Кнопка «Задать вопрос» → следующее сообщение уходит в OpenAI, ответ и вопрос сохраняются в истории диалога.
- `/reset` — очистка истории диалога.
- `/admin` (только для ID из `ADMIN`) — инлайн-панель:
  - 📊 Статистика — всего пользователей, новые за сегодня/7 дней, всего сообщений, среднее сообщений на пользователя; кнопка «Обновить».
  - 📢 Рассылка — текст (и опционально фото) всем зарегистрированным пользователям.
- Опциональный прокси для запросов к Telegram Bot API и OpenAI API.

## Стек

Python 3.10+, `aiogram` 3, SQLAlchemy (async) + `asyncpg`, PostgreSQL, `openai` SDK (`httpx`-транспорт).

## Переменные окружения

Скопируйте `.env.dist` в `.env` и заполните:

| Переменная | Описание |
|---|---|
| `BOT_TOKEN` | Токен бота от [@BotFather](https://t.me/BotFather) |
| `ADMIN` | Telegram ID администраторов через запятую (например `123,456`) |
| `USER_DB`, `PASSWORD_DB`, `NAME_DB` | Учётные данные PostgreSQL |
| `HOST_DB`, `PORT_DB` | Хост и порт PostgreSQL (в Docker Compose для бота задаются автоматически — `postgres:5432`) |
| `OPENAI_API_KEY` | Ключ OpenAI API |
| `OPENAI_MODEL` | Модель OpenAI (например `gpt-4o-mini`) |
| `HISTORY_LIMIT` | Сколько последних сообщений диалога подставлять в контекст |
| `PROXY` | URL прокси (`http://user:pass@host:port`), используется только если `USE_PROXY=true` |
| `USE_PROXY` | `true`/`false` — включить прокси для Telegram и OpenAI |

## Запуск через Docker Compose

```bash
cp .env.dist .env   # и заполнить значения
docker volume create chat-gpt-tg-postgres_data   # том объявлен как external — создать один раз вручную
docker compose up -d --build
```

Бот и PostgreSQL поднимутся отдельными сервисами; таблицы создаются автоматически при старте бота.

## Локальный запуск без Docker

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
pip install -r requirements.txt
cp .env.dist .env           # заполнить, HOST_DB/PORT_DB — адрес своего PostgreSQL
python -m src
```

PostgreSQL нужно поднять самостоятельно (локально или, например, только сервис `postgres` из `docker-compose.yaml`).

## Структура проекта

```
src/
  __main__.py           # точка входа: Bot/Dispatcher, регистрация роутеров, старт polling
  config.py              # настройки из .env (pydantic-settings)
  actions.py              # CallbackData для инлайн-кнопок админки
  database/
    connection.py         # async engine/session, create_tables
    models.py              # User, Message
    dal.py                 # UserDAL, DialogDAL, StatsDAL
  handlers/
    start.py                # /start
    chat.py                  # /reset, диалог с OpenAI
    admin/
      admin.py                 # /admin, меню
      stats.py                  # статистика
      mailing.py                 # рассылка
  middlewares/database.py   # открывает сессию БД на апдейт, коммит/роллбэк
  filters/admin.py           # IsAdmin — по ADMIN из .env
  keyboards/                  # клавиатуры (start, admin)
  states/                       # FSM-состояния (chat, mailing)
  utils/
    openai_client.py            # AsyncOpenAI клиент
    handlers_tools.py             # общие хелперы хендлеров
```

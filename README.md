# Тестирование UV и RUFF
## Структура проекта

```
├── src/app/
│   ├── main.py                 # Точка входа приложения
│   │
│   ├── api/                    # API слой с версионированием
│   │   ├── base.py             # Базовый роутер (/, /health)
│   │   └── v1/                 # API версия 1
│   │       ├── __init__.py     # Главный роутер v1
│   │       └── tasks.py        # Роутеры для задач
│   │
│   ├── domains/                # Доменные модули (Domain-Driven Design)
│   │   └── tasks/              # Доменный модуль задач
│   │       ├── model.py        # SQLAlchemy модель
│   │       ├── repository.py  # Репозиторий для работы с БД
│   │       ├── dependencies.py # Зависимости для инъекции зависимостей
│   │       ├── service.py      # Бизнес-логика
│   │       └── schemas.py      # Pydantic схемы
│   │
│   ├── core/                   # Ядро приложения
│   │   ├── base_model.py      # Базовая модель
│   │   ├── base_repository.py # Базовый репозиторий
│   │   ├── database.py        # Подключение к БД
│   │   ├── dependencies.py    # Базовые зависимости
│   │   ├── exceptions.py      # Обработчики исключений
│   │   ├── lifespan.py        # Управление жизненным циклом приложения
│   │   ├── middleware.py      # Настройка middleware (CORS)
│   │   └── schemas.py         # Общие схемы (StandardResponse)
│   │
│   └── utils/                  # Утилиты
│       ├── config.py          # Настройки приложения
│       └── logger.py          # Настройка логирования
│
├── migrations/                 # Миграции базы данных
```

## Установка и настройка

### Установка зависимостей

```bash
# Установка всех зависимостей (включая dev)
uv sync

# Установка только production зависимостей
uv sync --no-dev

# Обновление зависимостей
uv sync --upgrade
```

### Работа с зависимостями (uv)

#### Инициализация проекта

```bash
# Создать новый проект
uv init

# Обновить uv
uv self update

# Создать проект с указанием имени
uv init my-project

# Создать проект в существующей директории
uv init --name my-project

# Создать проект с указанием Python версии
uv init --python 3.12
```

#### Управление зависимостями

```bash
# Добавить новую зависимость
uv add package-name

# Добавить dev зависимость
uv add --dev package-name

# Добавить зависимость с версией
uv add "package-name>=1.0.0"

# Добавить зависимость из git репозитория
uv add git+https://github.com/user/repo.git

# Добавить зависимость из локального пути
uv add ./local-package

# Удалить зависимость
uv remove package-name

# Удалить dev зависимость
uv remove --dev package-name

# Обновить зависимости
uv sync --upgrade

# Обновить конкретный пакет
uv sync --upgrade-package package-name

# Показать установленные пакеты
uv pip list

# Показать дерево зависимостей
uv tree

# Показать устаревшие пакеты
uv pip list --outdated
```

#### Работа с виртуальным окружением

```bash
# Создать виртуальное окружение
uv venv

# Создать venv с указанием Python версии
uv venv --python 3.12

# Активировать виртуальное окружение (Windows)
.venv\Scripts\activate

# Активировать виртуальное окружение (Linux/Mac)
source .venv/bin/activate

# Запустить команду в виртуальном окружении (без активации)
uv run python script.py
uv run alembic upgrade head
uv run uvicorn src.app.main:app --reload

# Запустить Python REPL
uv run python

# Запустить скрипт с аргументами
uv run python script.py --arg value
```

#### Управление lock файлом

```bash
# Обновить lock файл
uv lock

# Обновить lock файл без обновления зависимостей
uv lock --no-update

# Проверить соответствие lock файла pyproject.toml
uv lock --check
```

#### Другие полезные команды

```bash
# Показать информацию о проекте
uv pip show package-name

# Экспортировать зависимости в requirements.txt
uv pip compile pyproject.toml -o requirements.txt

# Очистить кеш
uv cache clean

# Показать версию uv
uv --version

# Показать справку по команде
uv add --help
uv sync --help
```

### Линтинг и форматирование (ruff)

```bash
# Проверить код на ошибки
uv run ruff check .

# Исправить автоматически исправимые ошибки
uv run ruff check --fix .

# Форматировать код
uv run ruff format .

# Проверить конкретный файл или директорию
uv run ruff check src/app/
uv run ruff check src/app/core/base_repository.py

# Показать все доступные правила
uv run ruff rule --all

# Игнорировать конкретное правило
# Добавьте комментарий в код: # noqa: RULE_CODE
```


# CRM AI Tasks

Курсовой проект — CRM-система для управления задачами с Kanban-доской и ИИ-ассистентом.

## Стек технологий
- Python 3.12
- Flask (веб-фреймворк)
- SQLAlchemy (база данных SQLite)
- Flask-Login (аутентификация)
- PyJWT (JWT-токены)
- JavaScript (Fetch API, Drag-and-Drop)

## Установка и запуск

### Вариант 1: Из исходного кода
1. Установите Python 3.12
2. Клонируйте репозиторий:
   git clone https://github.com/Zhdanovkaptptpt/proekt-razrabotkapm.git
3. Перейдите в папку проекта:
   cd proekt-razrabotkapm
4. Создайте виртуальное окружение:
   python -m venv .venv
5. Активируйте его:
   .venv\Scripts\activate
6. Установите зависимости:
   pip install -r requirements.txt
7. Заполните базу тестовыми данными:
   python seed.py
8. Запустите сервер:
   python app.py
9. Браузер откроется автоматически на http://127.0.0.1:5000/

### Вариант 2: Запуск .exe файла
1. Скачайте app.exe из папки dist/
2. Запустите файл двойным кликом
3. Браузер откроется автоматически

## Тестовые аккаунты
- Менеджер: ivan_manager / manager123
- Исполнитель: petr_worker / worker123

## Тестирование
pytest tests/ -v

## Сборка в .exe
pip install pyinstaller
pyinstaller --onefile --add-data "templates;templates" --add-data "static;static" app.py

## Архитектура проекта
proekt-razrabotkapm/
├── app.py              # Точка входа, запуск сервера
├── auth.py             # Авторизация (login/register/logout)
├── api.py              # REST API (задачи, проекты)
├── models.py           # Модели БД (User, Project, Task, Comment)
├── decorators.py       # Декораторы (проверка ролей, JWT)
├── db_functions.py     # Функции для работы с БД
├── notifications.py    # Фоновые уведомления
├── ai_helper.py        # ИИ-ассистент
├── seed.py             # Заполнение БД тестовыми данными
├── view_db.py          # Просмотр содержимого БД
├── requirements.txt    # Зависимости
├── templates/          # HTML-шаблоны
│   ├── base.html       # Базовый шаблон
│   ├── index.html      # Главная страница
│   ├── login.html      # Вход
│   ├── register.html   # Регистрация
│   ├── dashboard.html  # Kanban-доска
│   └── admin.html      # Панель администратора
├── static/
│   ├── css/style.css   # Стили
│   └── js/kanban.js    # JavaScript (Drag-and-Drop, Fetch API)
└── tests/
    └── test_api.py     # Тесты API

## Функционал
- Регистрация и вход пользователей (3 роли: Admin, Manager, Worker)
- Kanban-доска с Drag-and-Drop (Todo → In Progress → Done)
- REST API с пагинацией и фильтрацией
- JWT-аутентификация для API
- Фоновые уведомления при изменении задач
- ИИ-ассистент (анализ задач и рекомендации)
- Адаптивный дизайн (мобильная версия)
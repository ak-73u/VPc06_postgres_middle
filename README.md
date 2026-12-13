# VPc06. PostgreSQL и psycopg2 (Средний трек)

Проект для работы с реляционной базой данных PostgreSQL на Python: создание связанных таблиц (`users` и `orders`), параметризованная запись данных в транзакциях, агрегация через `LEFT JOIN` + `SUM` и обёртка в класс `PostgresDriver`.

## Установка и запуск

1. Клонируйте репозиторий и перейдите в папку проекта.
2. Создайте и активируйте виртуальное окружение:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Установите зависимости:
   ```powershell
   pip install -r requirements.txt
   ```
4. Создайте файл `.env` на основе `.env.example` и укажите свой пароль от базы данных:
   ```powershell
   copy .env.example .env
   ```
5. Запустите скрипт:
   ```powershell
   python main.py
   ```

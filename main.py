import psycopg2
from postgres_driver import PostgresDriver


def main():
    try:
        with PostgresDriver() as db:
            # 1. Создаём таблицы users и orders
            db.create_tables()

            # 2. Добавляем 3 пользователей и сохраняем их реальные ID из базы
            anna_id = db.add_user("Анна", 19)
            ivan_id = db.add_user("Иван", 30)
            oleg_id = db.add_user("Олег", 25)

            # 3. Добавляем заказы двум пользователям (Олега оставляем без заказов)
            db.add_order(anna_id, 499.90)
            db.add_order(anna_id, 750.10)
            db.add_order(ivan_id, 850.00)

            # 4. Получаем сводку по всем пользователям (LEFT JOIN + SUM)
            totals = db.get_user_totals()

            # 5. Выводим в читабельном виде по убыванию суммы
            for name, total_amount in totals:
                print(f"{name} — {total_amount:.2f}")

    except psycopg2.Error as e:
        print(f"Ошибка при работе с PostgreSQL: {e}")


if __name__ == "__main__":
    main()

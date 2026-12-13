import os
import psycopg2
from dotenv import load_dotenv


class PostgresDriver:
    def __init__(self):
        load_dotenv()
        self.conn = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
        )

    def close(self):
        if self.conn is not None and not self.conn.closed:
            self.conn.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

    def create_tables(self):
        with self.conn:
            with self.conn.cursor() as cur:
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS users (
                        id   SERIAL PRIMARY KEY,
                        name TEXT NOT NULL,
                        age  INT CHECK (age >= 0)
                    );
                """)
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS orders (
                        id         SERIAL PRIMARY KEY,
                        user_id    INT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                        amount     NUMERIC(10, 2) NOT NULL,
                        created_at TIMESTAMP DEFAULT NOW()
                    );
                """)

    def add_user(self, name: str, age: int) -> int:
        with self.conn:
            with self.conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO users (name, age) VALUES (%s, %s) RETURNING id;",
                    (name, age),
                )
                return cur.fetchone()[0]

    def add_order(self, user_id: int, amount: float) -> None:
        with self.conn:
            with self.conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO orders (user_id, amount) VALUES (%s, %s);",
                    (user_id, amount),
                )

    def get_user_totals(self) -> list[tuple]:
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT u.name,
                       COALESCE(SUM(o.amount), 0) AS total_amount
                FROM users u
                LEFT JOIN orders o ON o.user_id = u.id
                GROUP BY u.id, u.name
                ORDER BY total_amount DESC;
            """)
            return cur.fetchall()

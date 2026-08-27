import sqlite3
import os
from pathlib import Path

DB_NAME = Path(__file__).parent/"../../estoque.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_table_login():
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
            """)
        conn.commit()
    conn.close()
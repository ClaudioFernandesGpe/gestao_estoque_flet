import sqlite3
import os
from pathlib import Path

DB_NAME = Path(__file__).parent/"../../estoque.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_database():
    with get_connection() as conn:
        cursor = conn.cursor()
        
        # Tabela de usuários
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
            """)
        
        # Tabela de produtos
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL,
                quantity INTEGER NOT NULL
            )
            """  
        )
        
        # Tabela de fornecedores
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS suppliers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                phone TEXT NOT NULL
            )
            """
        )
        
        
        
        conn.commit()
    conn.close()
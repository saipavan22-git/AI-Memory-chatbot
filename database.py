import sqlite3
import os

DB_PATH = os.path.join("data", "memory.db")


def get_connection():
    """
    Creates and returns a SQLite connection.
    """

    os.makedirs("data", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    return conn


def initialize_database():
    """
    Creates the database tables if they don't already exist.
    """

    conn = get_connection()

    with open("schema.sql", "r", encoding="utf-8") as file:
        schema = file.read()

    conn.executescript(schema)

    conn.commit()
    conn.close()
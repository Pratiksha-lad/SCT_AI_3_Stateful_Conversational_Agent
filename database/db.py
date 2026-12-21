
import sqlite3
import os

os.makedirs("database", exist_ok=True)

def get_connection():
    connection = sqlite3.connect(
        "database/chat_history.db",
        check_same_thread=False
    )
    return connection


def create_table():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS chat_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            role TEXT,
            message TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


from langgraph.checkpoint.sqlite import SqliteSaver
from config import DATABASE_PATH
import sqlite3
import os

os.makedirs("database", exist_ok=True)

connection = sqlite3.connect(
    DATABASE_PATH,
    check_same_thread=False
)

memory = SqliteSaver(connection)
memory.setup()

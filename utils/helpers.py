
from database.db import get_connection, create_table


def save_chat(user_id, role, message):
    create_table()

    connection = get_connection()

    connection.execute(
        "INSERT INTO chat_logs (user_id, role, message) VALUES (?, ?, ?)",
        (user_id, role, message)
    )

    connection.commit()
    connection.close()


def get_chat_history(user_id):
    create_table()

    connection = get_connection()

    cursor = connection.execute(
        "SELECT role, message FROM chat_logs WHERE user_id = ? ORDER BY id",
        (user_id,)
    )

    history = cursor.fetchall()
    connection.close()

    return history

from database import get_connection


def get_or_create_user(username):
    """
    Returns the user_id if the user exists.
    Otherwise creates a new user.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM users WHERE username = ?",
        (username,)
    )

    row = cursor.fetchone()

    if row:
        conn.close()
        return row["id"]

    cursor.execute(
        "INSERT INTO users(username) VALUES(?)",
        (username,)
    )

    conn.commit()

    user_id = cursor.lastrowid

    conn.close()

    return user_id


def save_memories(user_id, memories):
    """
    Save or update memories.

    Example:
    {
        "company":"Google",
        "diet":"Vegetarian"
    }
    """

    if not memories:
        return

    conn = get_connection()
    cursor = conn.cursor()

    for key, value in memories.items():

        cursor.execute(
            """
            INSERT INTO memories(user_id, memory_key, memory_value)
            VALUES (?, ?, ?)

            ON CONFLICT(user_id, memory_key)

            DO UPDATE SET

            memory_value = excluded.memory_value,
            updated_at = CURRENT_TIMESTAMP
            """,
            (user_id, key, value)
        )

    conn.commit()
    conn.close()


def get_memories(user_id):
    """
    Returns memories as a dictionary.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT memory_key, memory_value
        FROM memories
        WHERE user_id = ?
        """,
        (user_id,)
    )

    rows = cursor.fetchall()

    conn.close()

    memories = {}

    for row in rows:
        memories[row["memory_key"]] = row["memory_value"]

    return memories


def memories_as_text(user_id):
    """
    Converts memories into text for the LLM prompt.
    """

    memories = get_memories(user_id)

    if not memories:
        return "No stored memories."

    lines = []

    for key, value in memories.items():
        lines.append(f"{key}: {value}")

    return "\n".join(lines)


def display_memories(user_id):
    """
    Display memories nicely in the CLI.
    """

    memories = get_memories(user_id)

    if not memories:
        return "No memories stored."

    output = []

    for key, value in memories.items():
        output.append(f"• {key.title()}: {value}")

    return "\n".join(output)
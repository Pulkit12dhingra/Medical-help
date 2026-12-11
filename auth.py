"""Parameterized SQLite helpers for Medical Help authentication."""


def authenticate(cursor, username, password):
    """Return whether exactly one account matches the supplied credentials."""
    cursor.execute(
        "SELECT COUNT(*) FROM login WHERE name = ? AND password = ?",
        (username, password),
    )
    row = cursor.fetchone()
    return bool(row and row[0] == 1)


def register_user(cursor, name, age, password, gender):
    """Insert one account using bound parameters."""
    cursor.execute(
        "INSERT INTO login(name, age, password, gender) VALUES (?, ?, ?, ?)",
        (name, age, password, gender),
    )

from database.db_connection import get_connection

def authenticate(username, password):
    """
    Retorna o usuário se login e senha forem válidos,
    caso contrário, retorna None.
    """
    conn, cursor = get_connection()
    cursor.execute(
        "SELECT id, username, role FROM users WHERE username = ? AND password = ?",
        (username, password)
    )
    user = cursor.fetchone()
    conn.close()
    return user

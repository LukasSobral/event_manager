import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "event_manager.db"

def get_connection():
    """
    Cria e retorna uma conexão com o banco de dados SQLite.
    Retorna (conn, cursor) para permitir executar comandos SQL.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    return conn, cursor


def init_db():
    conn, cursor = get_connection()

    # Tabela de eventos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            date TEXT NOT NULL,
            theme TEXT NOT NULL
        )
    """)

    # Tabela de participantes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS participants (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            preferences TEXT
        )
    """)

    # Tabela de relação
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS event_participants (
            event_id INTEGER,
            participant_id INTEGER,
            PRIMARY KEY (event_id, participant_id),
            FOREIGN KEY (event_id) REFERENCES events(id),
            FOREIGN KEY (participant_id) REFERENCES participants(id)
        )
    """)

    # Tabela de usuários
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT DEFAULT 'user'
        )
    """)

    # Criar usuário admin padrão
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] == 0:
        cursor.execute(
            "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
            ("admin", "1234", "admin")
        )

    conn.commit()
    conn.close()

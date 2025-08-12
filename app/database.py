"""Simple SQLite database helper."""

import sqlite3
from pathlib import Path

# Path to the SQLite database file
DB_PATH = Path(__file__).resolve().parent.parent / "data" / "app.db"


def init_db() -> None:
    """Create database and tables if they do not exist."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        # Users table stores login data and email verification status
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                verified INTEGER NOT NULL DEFAULT 0,
                token TEXT
            )
            """
        )
        conn.commit()


def add_user(username: str, email: str, password_hash: str, token: str) -> None:
    """Insert a new user into the database."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO users (username, email, password_hash, token) VALUES (?, ?, ?, ?)",
            (username, email, password_hash, token),
        )
        conn.commit()


def verify_user(token: str) -> None:
    """Mark user as verified based on token."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE users SET verified = 1 WHERE token = ?",
            (token,),
        )
        conn.commit()


def get_user(username: str):
    """Retrieve a user by username."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, username, email, password_hash, verified FROM users WHERE username = ?",
            (username,),
        )
        return cursor.fetchone()

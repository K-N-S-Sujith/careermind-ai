import json
import os
import sqlite3
from pathlib import Path

from memory.career_preferences import CareerPreferences
from memory.user_profile import UserProfile


class LongTermMemory:
    """Persistent storage for user profiles, preferences, and interaction logs."""

    def __init__(self, db_path: str = "data/careermind_memory.db", database_url: str | None = None):
        self.database_url = database_url or os.getenv("DATABASE_URL")
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_tables()

    def _connect(self):
        return sqlite3.connect(str(self.db_path))

    def _init_tables(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS user_profiles (
                    user_id TEXT PRIMARY KEY,
                    data TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS career_preferences (
                    user_id TEXT PRIMARY KEY,
                    data TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS interaction_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id TEXT NOT NULL,
                    role TEXT NOT NULL,
                    content TEXT NOT NULL
                )
                """
            )

    def save_profile(self, profile: UserProfile) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT OR REPLACE INTO user_profiles (user_id, data) VALUES (?, ?)",
                (profile.user_id, profile.model_dump_json()),
            )

    def get_profile(self, user_id: str) -> UserProfile | None:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT data FROM user_profiles WHERE user_id = ?",
                (user_id,),
            ).fetchone()

        if not row:
            return None
        return UserProfile.model_validate_json(row[0])

    def save_preferences(self, preferences: CareerPreferences) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT OR REPLACE INTO career_preferences (user_id, data) VALUES (?, ?)",
                (preferences.user_id, preferences.model_dump_json()),
            )

    def get_preferences(self, user_id: str) -> CareerPreferences | None:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT data FROM career_preferences WHERE user_id = ?",
                (user_id,),
            ).fetchone()

        if not row:
            return None
        return CareerPreferences.model_validate_json(row[0])

    def log_interaction(self, user_id: str, role: str, content: str) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO interaction_history (user_id, role, content) VALUES (?, ?, ?)",
                (user_id, role, content),
            )

    def get_interactions(self, user_id: str, limit: int = 20) -> list[dict]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT role, content FROM interaction_history
                WHERE user_id = ?
                ORDER BY id DESC
                LIMIT ?
                """,
                (user_id, limit),
            ).fetchall()

        return [{"role": row[0], "content": row[1]} for row in reversed(rows)]

from memory.career_preferences import CareerPreferences
from memory.long_term import LongTermMemory
from memory.short_term import ShortTermMemory
from memory.user_profile import UserProfile


class MemoryManager:
    """Coordinates short-term conversation memory and long-term persistent memory."""

    def __init__(
        self,
        short_term: ShortTermMemory | None = None,
        long_term: LongTermMemory | None = None,
    ):
        self.short_term = short_term or ShortTermMemory()
        self.long_term = long_term or LongTermMemory()

    def add_interaction(self, user_id: str, role: str, content: str) -> None:
        self.short_term.add_message(user_id=user_id, role=role, content=content)
        self.long_term.log_interaction(user_id=user_id, role=role, content=content)

    def get_recent_messages(self, user_id: str) -> list[dict]:
        return self.short_term.get_messages(user_id)

    def save_profile(self, profile: UserProfile) -> None:
        self.long_term.save_profile(profile)

    def get_profile(self, user_id: str) -> UserProfile | None:
        return self.long_term.get_profile(user_id)

    def save_preferences(self, preferences: CareerPreferences) -> None:
        self.long_term.save_preferences(preferences)

    def get_preferences(self, user_id: str) -> CareerPreferences | None:
        return self.long_term.get_preferences(user_id)

    def get_user_context(self, user_id: str) -> dict:
        profile = self.get_profile(user_id)
        preferences = self.get_preferences(user_id)
        recent_messages = self.get_recent_messages(user_id)

        return {
            "user_id": user_id,
            "profile": profile.model_dump() if profile else None,
            "preferences": preferences.model_dump() if preferences else None,
            "recent_messages": recent_messages,
        }

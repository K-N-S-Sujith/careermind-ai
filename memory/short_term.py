from collections import defaultdict


class ShortTermMemory:
    """Stores recent conversation turns per user in memory."""

    def __init__(self, max_messages: int = 10):
        if max_messages <= 0:
            raise ValueError("max_messages must be positive")
        self.max_messages = max_messages
        self._conversations: dict[str, list[dict]] = defaultdict(list)

    def add_message(self, user_id: str, role: str, content: str) -> None:
        if not user_id or not user_id.strip():
            raise ValueError("user_id cannot be empty")
        if not content or not content.strip():
            raise ValueError("content cannot be empty")

        history = self._conversations[user_id]
        history.append({"role": role, "content": content})
        if len(history) > self.max_messages:
            self._conversations[user_id] = history[-self.max_messages :]

    def get_messages(self, user_id: str) -> list[dict]:
        return list(self._conversations.get(user_id, []))

    def clear(self, user_id: str) -> None:
        self._conversations.pop(user_id, None)

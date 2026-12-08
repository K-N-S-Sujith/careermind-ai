from memory.long_term import LongTermMemory
from memory.memory_manager import MemoryManager
from memory.short_term import ShortTermMemory
from memory.user_profile import UserProfile


def test_memory_manager_context(tmp_path):
    manager = MemoryManager(
        short_term=ShortTermMemory(max_messages=5),
        long_term=LongTermMemory(db_path=str(tmp_path / "mm.db")),
    )

    manager.save_profile(UserProfile(user_id="u1", name="Alice", skills=["Python"]))
    manager.add_interaction("u1", "user", "Hello")

    ctx = manager.get_user_context("u1")
    assert ctx["profile"]["name"] == "Alice"
    assert len(ctx["recent_messages"]) == 1
    assert manager.get_user_context("u2")["profile"] is None

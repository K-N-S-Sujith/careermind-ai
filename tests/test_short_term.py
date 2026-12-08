from memory.short_term import ShortTermMemory


def test_short_term_memory_limit_and_isolation():
    mem = ShortTermMemory(max_messages=2)
    mem.add_message("user-1", "user", "First")
    mem.add_message("user-1", "assistant", "Second")
    mem.add_message("user-1", "user", "Third")
    mem.add_message("user-2", "user", "Other user")

    assert len(mem.get_messages("user-1")) == 2
    assert mem.get_messages("user-1")[0]["content"] == "Second"
    assert len(mem.get_messages("user-2")) == 1

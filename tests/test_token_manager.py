from rag.token_manager import TokenManager


def test_estimate_tokens():
    manager = TokenManager(max_tokens=100, chars_per_token=4)

    assert manager.estimate_tokens("") == 0
    assert manager.estimate_tokens("abcd") == 1
    assert manager.estimate_tokens("abcdefgh") == 2


def test_truncate_to_tokens():
    manager = TokenManager(max_tokens=10, chars_per_token=4)
    long_text = "A" * 100

    truncated = manager.truncate_to_tokens(long_text, max_tokens=5)

    assert len(truncated) <= 23
    assert truncated.endswith("...")


def test_fit_blocks_respects_budget():
    manager = TokenManager(max_tokens=15, chars_per_token=4)
    blocks = ["A" * 40, "B" * 40, "C" * 40]

    selected = manager.fit_blocks(blocks)

    assert len(selected) == 1
    assert selected[0] == "A" * 40

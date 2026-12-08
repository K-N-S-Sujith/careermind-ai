class TokenManager:
    """Simple token-aware budget manager for RAG prompts and context."""

    def __init__(self, max_tokens=1500, chars_per_token=4):
        if max_tokens <= 0:
            raise ValueError("max_tokens must be positive")
        if chars_per_token <= 0:
            raise ValueError("chars_per_token must be positive")

        self.max_tokens = max_tokens
        self.chars_per_token = chars_per_token

    def estimate_tokens(self, text: str) -> int:
        """Estimate token count using character length."""
        if not text:
            return 0
        return max(1, (len(text) + self.chars_per_token - 1) // self.chars_per_token)

    def truncate_to_tokens(self, text: str, max_tokens: int | None = None) -> str:
        """Trim text so it stays within the given token budget."""
        if not text:
            return ""

        limit = max_tokens if max_tokens is not None else self.max_tokens
        if limit <= 0:
            return ""

        max_chars = limit * self.chars_per_token
        if len(text) <= max_chars:
            return text

        return text[:max_chars].rstrip() + "..."

    def fit_blocks(self, blocks: list[str], max_tokens: int | None = None) -> list[str]:
        """Keep as many text blocks as fit within the token budget."""
        budget = max_tokens if max_tokens is not None else self.max_tokens
        selected = []
        used_tokens = 0

        for block in blocks:
            block_tokens = self.estimate_tokens(block)
            if used_tokens + block_tokens <= budget:
                selected.append(block)
                used_tokens += block_tokens
                continue

            remaining_tokens = budget - used_tokens
            if remaining_tokens > 10:
                selected.append(self.truncate_to_tokens(block, remaining_tokens))
            break

        return selected

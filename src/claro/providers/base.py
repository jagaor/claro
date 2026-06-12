"""Chat provider interface.

Agents are written against this contract. Every agent also implements a
deterministic path, so an LLM is an *enhancement*, never a single point of
failure: if a call fails or returns unparseable output, the agent falls
back to its deterministic logic and the trace records it.
"""

from abc import ABC, abstractmethod
from typing import Optional


class ChatProvider(ABC):
    name: str = "provider"
    is_live: bool = False

    @abstractmethod
    def complete(
        self,
        system: str,
        user: str,
        json_response: bool = False,
        temperature: float = 0.2,
        max_tokens: int = 900,
    ) -> Optional[str]:
        """Return the model's text, or None if unavailable (callers must
        handle None by using their deterministic fallback)."""

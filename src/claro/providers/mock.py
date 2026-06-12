"""Mock provider: forces every agent onto its deterministic path.

This is a first-class run mode, not a test shim — it powers the offline
demo, the CI pipeline, and the eval suite, and it is the behavior the
system degrades to when Foundry is unreachable in live mode.
"""

from typing import Optional

from .base import ChatProvider


class MockProvider(ChatProvider):
    name = "mock"
    is_live = False

    def complete(
        self,
        system: str,
        user: str,
        json_response: bool = False,
        temperature: float = 0.2,
        max_tokens: int = 900,
    ) -> Optional[str]:
        return None  # signals "use your deterministic fallback"

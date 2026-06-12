"""Microsoft Foundry chat provider.

Talks to a Foundry model deployment over the OpenAI-compatible chat
completions API using plain HTTPS (no heavy SDK pinning). Both endpoint
flavors are supported and auto-detected:

- Azure OpenAI style:   https://<res>.openai.azure.com
      → /openai/deployments/<deployment>/chat/completions
- Foundry Models style: https://<res>.services.ai.azure.com
      → /models/chat/completions  (model passed in the body)

Failures return None — agents then take their deterministic fallback and
the pipeline keeps working. See docs/AZURE_FOUNDRY_SETUP.md.
"""

from typing import Optional

import httpx

from ..config import settings
from .base import ChatProvider


class FoundryProvider(ChatProvider):
    name = "foundry"
    is_live = True

    def __init__(self) -> None:
        self.endpoint = settings.foundry_endpoint.rstrip("/")
        self.deployment = settings.foundry_deployment
        self.api_version = settings.foundry_api_version
        self.last_error: Optional[str] = None

    def _url(self) -> str:
        if "services.ai.azure.com" in self.endpoint:
            return "{}/models/chat/completions?api-version={}".format(
                self.endpoint, self.api_version
            )
        return "{}/openai/deployments/{}/chat/completions?api-version={}".format(
            self.endpoint, self.deployment, self.api_version
        )

    def complete(
        self,
        system: str,
        user: str,
        json_response: bool = False,
        temperature: float = 0.2,
        max_tokens: int = 900,
    ) -> Optional[str]:
        body = {
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        if "services.ai.azure.com" in self.endpoint:
            body["model"] = self.deployment
        if json_response:
            body["response_format"] = {"type": "json_object"}

        try:
            response = httpx.post(
                self._url(),
                headers={
                    "api-key": settings.foundry_api_key,
                    "Content-Type": "application/json",
                },
                json=body,
                timeout=60.0,
            )
            response.raise_for_status()
            self.last_error = None
            return response.json()["choices"][0]["message"]["content"]
        except Exception as exc:  # degrade to deterministic path, never crash
            self.last_error = "{}: {}".format(type(exc).__name__, exc)
            return None


def make_provider() -> ChatProvider:
    """Factory honoring CLARO_MODE."""
    if settings.live:
        return FoundryProvider()
    from .mock import MockProvider

    return MockProvider()

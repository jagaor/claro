"""Runtime configuration loaded from environment variables / .env file."""

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

ROOT_DIR = Path(__file__).resolve().parents[2]
KNOWLEDGE_DIR = ROOT_DIR / "data" / "knowledge"
WEB_DIR = ROOT_DIR / "web"


def _load_dotenv(path: Path) -> None:
    """Tiny .env loader (no external dependency). Existing env vars win."""
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key, value = key.strip(), value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


_load_dotenv(ROOT_DIR / ".env")


@dataclass
class Settings:
    """All knobs in one place; values resolved once at import time."""

    mode: str = field(default_factory=lambda: os.getenv("CLARO_MODE", "mock").lower())

    foundry_endpoint: str = field(default_factory=lambda: os.getenv("FOUNDRY_ENDPOINT", ""))
    foundry_api_key: str = field(default_factory=lambda: os.getenv("FOUNDRY_API_KEY", ""))
    foundry_deployment: str = field(
        default_factory=lambda: os.getenv("FOUNDRY_MODEL_DEPLOYMENT", "gpt-4o")
    )
    foundry_api_version: str = field(
        default_factory=lambda: os.getenv("FOUNDRY_API_VERSION", "2024-10-21")
    )

    iq_search_endpoint: str = field(
        default_factory=lambda: os.getenv("FOUNDRY_IQ_SEARCH_ENDPOINT", "")
    )
    iq_api_key: str = field(default_factory=lambda: os.getenv("FOUNDRY_IQ_API_KEY", ""))
    iq_knowledge_base: str = field(
        default_factory=lambda: os.getenv("FOUNDRY_IQ_KNOWLEDGE_BASE", "claro-programs")
    )
    iq_api_version: str = field(
        default_factory=lambda: os.getenv("FOUNDRY_IQ_API_VERSION", "2025-08-01-preview")
    )

    host: str = field(default_factory=lambda: os.getenv("CLARO_HOST", "127.0.0.1"))
    port: int = field(default_factory=lambda: int(os.getenv("CLARO_PORT", "8000")))

    @property
    def live(self) -> bool:
        """True when configured to call Microsoft Foundry for live inference."""
        return self.mode == "foundry" and bool(self.foundry_endpoint)

    @property
    def iq_live(self) -> bool:
        """True when a Foundry IQ knowledge base endpoint is configured."""
        return bool(self.iq_search_endpoint)


settings = Settings()

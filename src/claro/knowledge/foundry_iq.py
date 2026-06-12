"""Foundry IQ knowledge base client (agentic retrieval).

Foundry IQ is Microsoft's managed knowledge layer: it unifies sources
behind one retrieval endpoint (built on Azure AI Search) and returns
grounded, citable passages — exactly the contract Claro's verifier needs.

In live mode this client calls the knowledge base `retrieve` action; the
response chunks are mapped back onto the local corpus metadata (which
carries the machine-readable rule trees the deterministic engine consumes).
On any failure it degrades gracefully to the local emulator so a demo
never dies on stage — and the trace records that a fallback happened.

Seeding: `scripts/seed_foundry_iq.py` uploads `data/knowledge/*.md` into
the search index backing the knowledge base.
"""

import json
from typing import Dict, List, Optional

import httpx

from ..config import settings
from ..models import CaseProfile, Citation, RetrievedProgram
from .base import KnowledgeStore
from .corpus import Program, load_corpus
from .local_store import LocalKnowledgeStore


class FoundryIQStore(KnowledgeStore):
    name = "foundry-iq"

    def __init__(self, corpus: Dict[str, Program]):
        self.corpus = corpus
        self.fallback = LocalKnowledgeStore(corpus)
        self.last_error: Optional[str] = None

    def _endpoint(self) -> str:
        return "{}/knowledgeBases('{}')/retrieve?api-version={}".format(
            settings.iq_search_endpoint.rstrip("/"),
            settings.iq_knowledge_base,
            settings.iq_api_version,
        )

    def _parse_chunks(self, payload: dict) -> List[dict]:
        """Tolerant extraction across preview API response shapes."""
        for key in ("references", "chunks", "results", "value"):
            if isinstance(payload.get(key), list):
                return payload[key]
        response = payload.get("response")
        if isinstance(response, list):
            chunks: List[dict] = []
            for message in response:
                for part in message.get("content", []):
                    text = part.get("text")
                    if text:
                        try:
                            chunks.extend(json.loads(text))
                        except (ValueError, TypeError):
                            pass
            return chunks
        return []

    def retrieve(
        self, profile: CaseProfile, query: str, includes: List[str]
    ) -> List[RetrievedProgram]:
        self.last_error = None
        try:
            corpus_filter = " or ".join("corpus eq '{}'".format(c) for c in includes)
            response = httpx.post(
                self._endpoint(),
                headers={
                    "api-key": settings.iq_api_key,
                    "Content-Type": "application/json",
                },
                json={
                    "messages": [
                        {
                            "role": "user",
                            "content": [{"type": "text", "text": query}],
                        }
                    ],
                    # One knowledge base can serve several corpora in the
                    # demo; production maps each to its own KB. Scope to the
                    # corpora that apply to the user's jurisdiction.
                    "filter": corpus_filter,
                },
                timeout=30.0,
            )
            response.raise_for_status()
            chunks = self._parse_chunks(response.json())
            results = self._merge_with_corpus(chunks, includes)
            if results:
                return results
            self.last_error = "knowledge base returned no usable chunks"
        except Exception as exc:  # network, auth, schema drift — degrade, don't die
            self.last_error = "{}: {}".format(type(exc).__name__, exc)
        return self.fallback.retrieve(profile, query, includes)

    def _merge_with_corpus(
        self, chunks: List[dict], includes: List[str]
    ) -> List[RetrievedProgram]:
        """Attach retrieved passages to corpus programs (which hold the rules)."""
        by_program: Dict[str, List[Citation]] = {}
        scores: Dict[str, float] = {}
        for chunk in chunks:
            program_id = (
                chunk.get("program_id")
                or chunk.get("sourceData", {}).get("program_id")
                or ""
            )
            if program_id not in self.corpus:
                continue
            program = self.corpus[program_id]
            if program.corpus_id not in includes:
                continue  # defense in depth besides the server-side filter
            by_program.setdefault(program_id, []).append(
                Citation(
                    program_id=program_id,
                    section=chunk.get("section", "§"),
                    quote=str(chunk.get("content") or chunk.get("text") or "")[:500],
                    source=program.source,
                )
            )
            scores[program_id] = max(
                scores.get(program_id, 0.0), float(chunk.get("score", 1.0))
            )

        results = [
            RetrievedProgram(
                program_id=pid,
                name=self.corpus[pid].name,
                summary=self.corpus[pid].summary,
                score=round(scores.get(pid, 1.0), 3),
                passages=citations[:2],
            )
            for pid, citations in by_program.items()
        ]
        results.sort(key=lambda r: -r.score)
        return results


def make_knowledge_store(corpus: Optional[Dict[str, Program]] = None) -> KnowledgeStore:
    """Factory: Foundry IQ when configured, local emulator otherwise."""
    corpus = corpus or load_corpus()
    if settings.iq_live:
        return FoundryIQStore(corpus)
    return LocalKnowledgeStore(corpus)

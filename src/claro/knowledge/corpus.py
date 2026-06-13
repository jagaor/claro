"""Program corpus loader — multi-country, multi-region, multi-language.

Each corpus lives in a subdirectory of `data/knowledge/` holding program
documents in that corpus's language:

    data/knowledge/
      es-estatal/     Spain — state-level benefits (Spanish)
      es-andalucia/   Andalusia — regional benefits (Spanish)
      alderbrook/     fictional demo jurisdiction (English)

A user-selectable jurisdiction maps to ONE OR MORE corpora that stack:
choosing "Spain · Andalusia" evaluates state benefits *and* Andalusian
benefits together, exactly as entitlements really accumulate. National and
regional rules are scoped to the user's location and never mixed across
countries.

Every program is a human-readable document with YAML frontmatter carrying
the machine-readable eligibility rule tree. The body uses `### §x.y Title`
section anchors; the rule tree cites those anchors, which is how every
criterion in the UI links back to the exact passage that justifies it.

Adapting Claro to a new region = dropping its corpus into a new directory
(and, in production, its own Foundry IQ knowledge base) and registering a
selectable jurisdiction. The engine doesn't change.
"""

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import yaml

from ..config import KNOWLEDGE_DIR

_SECTION_RE = re.compile(r"^###\s+(§[\d.]+)\s+(.+)$")

# User-selectable jurisdictions. `includes` are corpus directory names that
# stack (state + region). Each carries its natural `locale`: the UI language
# follows the jurisdiction so a person never sees the interface in one
# language and the (official-language) benefit rules in another. Labels are
# bilingual so the selector itself is fully translated.
SELECTABLE_JURISDICTIONS: List[Dict[str, Any]] = [
    {
        "id": "es-andalucia",
        "country": "España",
        "region": "Andalucía",
        "label_es": "España · Andalucía",
        "label_en": "Spain · Andalusia",
        "locale": "es",
        "includes": ["es-estatal", "es-andalucia"],
    },
    {
        "id": "alderbrook",
        "country": "Alderbrook (demo)",
        "region": "—",
        "label_es": "Alderbrook (demo)",
        "label_en": "Alderbrook (demo)",
        "locale": "en",
        "includes": ["alderbrook"],
    },
]

# Shown disabled in the UI to make the multi-region design legible.
COMING_SOON = [
    {"es": "España · Madrid", "en": "Spain · Madrid"},
    {"es": "España · Cataluña", "en": "Spain · Catalonia"},
    {"es": "España · Comunidad Valenciana", "en": "Spain · Valencia"},
]


@dataclass
class Program:
    id: str
    name: str
    summary: str
    benefit: str
    apply_url: str
    documents: List[str]
    deadline_note: str
    eligibility: Dict[str, Any]
    corpus_id: str = "es-estatal"  # directory it was loaded from
    country: str = "España"
    region: str = ""  # "" = country-wide (state level)
    level: str = "estatal"  # estatal | autonomica | local | demo
    locale: str = "es"
    currency: str = "EUR"
    category: str = ""
    source_url: str = ""
    source_date: str = ""
    sections: Dict[str, Tuple[str, str]] = field(default_factory=dict)
    body: str = ""

    @property
    def source(self) -> str:
        bits = [self.name]
        if self.source_url:
            bits.append(self.source_url)
        if self.source_date:
            bits.append("datos {}".format(self.source_date))
        return " — ".join(bits)


def _parse_sections(body: str) -> Dict[str, Tuple[str, str]]:
    """Map '§x.y' anchors to (title, first paragraph of the section)."""
    sections: Dict[str, Tuple[str, str]] = {}
    current_anchor = None
    current_title = ""
    buffer: List[str] = []

    def flush() -> None:
        if current_anchor:
            text = " ".join(line.strip() for line in buffer if line.strip())
            sections[current_anchor] = (current_title, text)

    for line in body.splitlines():
        m = _SECTION_RE.match(line)
        if m:
            flush()
            current_anchor, current_title = m.group(1), m.group(2).strip()
            buffer = []
        elif current_anchor is not None:
            if line.startswith("#"):  # next non-anchor heading ends the section
                flush()
                current_anchor = None
                buffer = []
            else:
                buffer.append(line)
    flush()
    return sections


def _parse_document(path: Path, corpus_id: str) -> Program:
    raw = path.read_text(encoding="utf-8")
    if not raw.startswith("---"):
        raise ValueError("{}: missing YAML frontmatter".format(path.name))
    _, frontmatter, body = raw.split("---", 2)
    meta = yaml.safe_load(frontmatter)
    return Program(
        id=meta["id"],
        name=meta["name"],
        summary=meta.get("summary", ""),
        benefit=meta.get("benefit", ""),
        apply_url=meta.get("apply_url", ""),
        documents=list(meta.get("documents", [])),
        deadline_note=meta.get("deadline_note", ""),
        eligibility=meta.get("eligibility", {}),
        corpus_id=corpus_id,
        country=meta.get("country", "España"),
        region=meta.get("region", ""),
        level=meta.get("level", "estatal"),
        locale=meta.get("locale", "es"),
        currency=meta.get("currency", "EUR"),
        category=meta.get("category", ""),
        source_url=meta.get("source_url", ""),
        source_date=meta.get("source_date", ""),
        sections=_parse_sections(body),
        body=body.strip(),
    )


def load_corpus(directory: Path = KNOWLEDGE_DIR) -> Dict[str, Program]:
    """Load every program of every corpus directory, keyed by program id."""
    corpus: Dict[str, Program] = {}
    for corpus_dir in sorted(p for p in directory.iterdir() if p.is_dir()):
        for path in sorted(corpus_dir.glob("*.md")):
            program = _parse_document(path, corpus_dir.name)
            corpus[program.id] = program
    if not corpus:
        raise RuntimeError("No program documents found in {}".format(directory))
    return corpus


def selectable_jurisdictions() -> List[Dict[str, Any]]:
    return SELECTABLE_JURISDICTIONS


def resolve_jurisdiction(jurisdiction_id: str) -> Optional[Dict[str, Any]]:
    for jurisdiction in SELECTABLE_JURISDICTIONS:
        if jurisdiction["id"] == jurisdiction_id:
            return jurisdiction
    return None

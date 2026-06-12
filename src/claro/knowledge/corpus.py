"""Program corpus loader — multi-jurisdiction, multi-language.

Each jurisdiction is a subdirectory of `data/knowledge/` holding program
documents in that jurisdiction's language:

    data/knowledge/
      alderbrook/   sample programs, English
      valdeluz/     sample programs, Spanish

Every program is a human-readable document with YAML frontmatter carrying
the machine-readable eligibility rule tree. The body uses `### §x.y Title`
section anchors; the rule tree cites those anchors, which is how every
criterion in the UI links back to the exact passage that justifies it.

Adapting Claro to a new country = dropping that country's corpus into a
new subdirectory (and, in production, its own Foundry IQ knowledge base).
The engine doesn't change.
"""

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Tuple

import yaml

from ..config import KNOWLEDGE_DIR

_SECTION_RE = re.compile(r"^###\s+(§[\d.]+)\s+(.+)$")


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
    jurisdiction_id: str = "alderbrook"
    jurisdiction_label: str = ""
    locale: str = "en"
    currency: str = "EUR"
    category: str = ""
    sections: Dict[str, Tuple[str, str]] = field(default_factory=dict)
    body: str = ""

    @property
    def source(self) -> str:
        return "{} (sample corpus)".format(self.name)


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


def _parse_document(path: Path, jurisdiction_id: str) -> Program:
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
        jurisdiction_id=meta.get("jurisdiction_id", jurisdiction_id),
        jurisdiction_label=meta.get("jurisdiction", jurisdiction_id),
        locale=meta.get("locale", "en"),
        currency=meta.get("currency", "EUR"),
        category=meta.get("category", ""),
        sections=_parse_sections(body),
        body=body.strip(),
    )


def load_corpus(directory: Path = KNOWLEDGE_DIR) -> Dict[str, Program]:
    """Load every program of every jurisdiction, keyed by program id."""
    corpus: Dict[str, Program] = {}
    for jurisdiction_dir in sorted(p for p in directory.iterdir() if p.is_dir()):
        for path in sorted(jurisdiction_dir.glob("*.md")):
            program = _parse_document(path, jurisdiction_dir.name)
            corpus[program.id] = program
    if not corpus:
        raise RuntimeError("No program documents found in {}".format(directory))
    return corpus


def jurisdictions(corpus: Dict[str, Program]) -> List[Dict[str, str]]:
    """Distinct jurisdictions present in the corpus (for the UI selector)."""
    seen: Dict[str, Dict[str, str]] = {}
    for program in corpus.values():
        seen.setdefault(
            program.jurisdiction_id,
            {
                "id": program.jurisdiction_id,
                "label": program.jurisdiction_label,
                "locale": program.locale,
            },
        )
    return list(seen.values())

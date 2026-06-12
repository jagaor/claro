"""Program corpus loader.

Each program lives in `data/knowledge/<id>.md` as a human-readable document
with YAML frontmatter that carries the machine-readable eligibility rule
tree. The body uses `### §x.y Title` section anchors; the rule tree cites
those anchors, which is how every criterion in the UI links back to the
exact passage that justifies it.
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


def _parse_document(path: Path) -> Program:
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
        sections=_parse_sections(body),
        body=body.strip(),
    )


def load_corpus(directory: Path = KNOWLEDGE_DIR) -> Dict[str, Program]:
    """Load every program document, keyed by program id."""
    corpus: Dict[str, Program] = {}
    for path in sorted(directory.glob("*.md")):
        program = _parse_document(path)
        corpus[program.id] = program
    if not corpus:
        raise RuntimeError("No program documents found in {}".format(directory))
    return corpus

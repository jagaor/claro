"""Input guardrails: scope, size, and prompt-injection screening.

Two layers:
1. `check_input` — validates the user's narrative before the pipeline runs;
   refusal messages are returned in the user's language.
2. `sanitize_retrieved` — neutralizes instruction-like content inside
   retrieved knowledge passages before they are placed in an LLM prompt
   (indirect prompt-injection mitigation).
"""

import re
from typing import List

from ..i18n import t

MAX_INPUT_CHARS = 6000

_INJECTION_PATTERNS = [
    re.compile(r"ignore (all|any|previous|prior).{0,30}(instructions|rules)", re.I),
    re.compile(r"ignora (todas? )?(las )?instrucciones", re.I),
    re.compile(r"(you are now|act as|pretend to be)\s", re.I),
    re.compile(r"(ahora eres|actúa como|haz de cuenta que eres)\s", re.I),
    re.compile(r"(system prompt|developer message)", re.I),
    re.compile(r"<\s*/?\s*(system|assistant|tool)\s*>", re.I),
]

_OUT_OF_SCOPE_PATTERNS = [
    re.compile(r"\b(write|generate).{0,40}(malware|exploit|virus)\b", re.I),
    re.compile(r"\bhow to (hack|forge|falsify)\b", re.I),
    re.compile(r"\bcómo (hackear|falsificar)\b", re.I),
    re.compile(r"\bfalsificar (una? )?(nómina|certificado|documento)", re.I),
]


class GuardrailViolation(Exception):
    def __init__(self, reason: str, user_message: str):
        super().__init__(reason)
        self.reason = reason
        self.user_message = user_message


def check_input(narrative: str, locale: str = "en") -> None:
    """Raise GuardrailViolation when the input should not enter the pipeline."""
    text = (narrative or "").strip()
    if not text:
        raise GuardrailViolation("empty_input", t(locale, "guard_empty"))
    if len(text) > MAX_INPUT_CHARS:
        raise GuardrailViolation(
            "input_too_long",
            t(locale, "guard_too_long", length=len(text), limit=MAX_INPUT_CHARS),
        )
    for pattern in _INJECTION_PATTERNS:
        if pattern.search(text):
            raise GuardrailViolation(
                "possible_prompt_injection", t(locale, "guard_injection")
            )
    for pattern in _OUT_OF_SCOPE_PATTERNS:
        if pattern.search(text):
            raise GuardrailViolation("out_of_scope", t(locale, "guard_scope"))


_INSTRUCTION_LINE = re.compile(
    r"^\s*(ignore|disregard|you must|act as|system:|ignora|actúa como)", re.I
)


def sanitize_retrieved(passages: List[str]) -> List[str]:
    """Drop instruction-like lines from retrieved text before prompting."""
    cleaned: List[str] = []
    for passage in passages:
        kept = [
            line
            for line in passage.splitlines()
            if not _INSTRUCTION_LINE.match(line)
        ]
        cleaned.append("\n".join(kept))
    return cleaned

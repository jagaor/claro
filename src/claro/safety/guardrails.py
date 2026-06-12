"""Input guardrails: scope, size, and prompt-injection screening.

Two layers:
1. `check_input` — validates the user's narrative before the pipeline runs.
2. `sanitize_retrieved` — neutralizes instruction-like content inside
   retrieved knowledge passages before they are placed in an LLM prompt
   (indirect prompt-injection mitigation).
"""

import re
from typing import List

MAX_INPUT_CHARS = 6000

_INJECTION_PATTERNS = [
    re.compile(r"ignore (all|any|previous|prior).{0,30}(instructions|rules)", re.I),
    re.compile(r"(you are now|act as|pretend to be)\s", re.I),
    re.compile(r"(system prompt|developer message)", re.I),
    re.compile(r"<\s*/?\s*(system|assistant|tool)\s*>", re.I),
]

_OUT_OF_SCOPE_PATTERNS = [
    re.compile(r"\b(write|generate).{0,40}(malware|exploit|virus)\b", re.I),
    re.compile(r"\bhow to (hack|forge|falsify)\b", re.I),
]


class GuardrailViolation(Exception):
    def __init__(self, reason: str, user_message: str):
        super().__init__(reason)
        self.reason = reason
        self.user_message = user_message


def check_input(narrative: str) -> None:
    """Raise GuardrailViolation when the input should not enter the pipeline."""
    text = (narrative or "").strip()
    if not text:
        raise GuardrailViolation(
            "empty_input",
            "Please describe your situation so we can check which programs may help.",
        )
    if len(text) > MAX_INPUT_CHARS:
        raise GuardrailViolation(
            "input_too_long",
            "Your description is too long ({} characters). Please keep it under {}.".format(
                len(text), MAX_INPUT_CHARS
            ),
        )
    for pattern in _INJECTION_PATTERNS:
        if pattern.search(text):
            raise GuardrailViolation(
                "possible_prompt_injection",
                "Part of your message looks like an instruction to the AI system "
                "rather than a description of your situation. Please describe "
                "your circumstances in your own words.",
            )
    for pattern in _OUT_OF_SCOPE_PATTERNS:
        if pattern.search(text):
            raise GuardrailViolation(
                "out_of_scope",
                "Claro only helps with public support programs and benefit "
                "paperwork. It can't help with that request.",
            )


_INSTRUCTION_LINE = re.compile(
    r"^\s*(ignore|disregard|you must|act as|system:)", re.I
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

"""PII redaction applied before any narrative leaves the user's machine.

The redacted text is what gets sent to the model, stored in the case state,
and shown in traces/logs. Patterns cover the identifiers most likely to
appear in benefit-related messages (EU/US oriented sample set).
"""

import re
from typing import Tuple

_PATTERNS = [
    # e-mail addresses
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), "[email]"),
    # IBAN (generic two letters + 13-32 alphanumerics)
    (re.compile(r"\b[A-Z]{2}\d{2}[A-Z0-9]{10,28}\b"), "[bank-account]"),
    # Spanish DNI/NIE (8 digits + letter / X-Y-Z prefix)
    (re.compile(r"\b[XYZxyz]?\d{7,8}[A-Za-z]\b"), "[id-number]"),
    # US SSN
    (re.compile(r"\b\d{3}-\d{2}-\d{4}\b"), "[id-number]"),
    # Phone numbers (7+ digits, optional separators / country code)
    (re.compile(r"(?<!\d)(?:\+?\d[\s().-]?){8,14}\d(?!\d)"), "[phone]"),
    # Card-like long digit runs
    (re.compile(r"\b(?:\d[ -]?){13,19}\b"), "[card-number]"),
]


def redact_pii(text: str) -> Tuple[str, int]:
    """Return (redacted_text, number_of_redactions)."""
    total = 0
    for pattern, token in _PATTERNS:
        text, n = pattern.subn(token, text)
        total += n
    return text, total

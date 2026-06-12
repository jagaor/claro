"""Lightweight tracing for the multi-agent pipeline.

Every agent step is recorded as a TraceEvent and returned with the API
response, so the UI can replay the real reasoning timeline. If the
`opentelemetry-sdk` package is installed and configured, spans are also
exported through OpenTelemetry — the contract is identical either way.
"""

import time
from contextlib import contextmanager
from typing import Any, Dict, Iterator, List, Optional

from .models import TraceEvent

try:  # optional dependency — mirrors spans to OpenTelemetry when present
    from opentelemetry import trace as _otel_trace

    _otel_tracer = _otel_trace.get_tracer("claro")
except Exception:  # pragma: no cover - exercised only without the package
    _otel_tracer = None


class Tracer:
    """Collects an ordered list of spans for one pipeline run."""

    def __init__(self) -> None:
        self.events: List[TraceEvent] = []
        self._seq = 0

    @contextmanager
    def span(
        self, agent: str, step: str, detail: str = "", meta: Optional[Dict[str, Any]] = None
    ) -> Iterator[Dict[str, Any]]:
        """Record a step. The yielded dict lets the caller append metadata."""
        self._seq += 1
        seq = self._seq
        started = time.perf_counter()
        extra: Dict[str, Any] = dict(meta or {})

        otel_cm = (
            _otel_tracer.start_as_current_span("{}:{}".format(agent, step))
            if _otel_tracer
            else None
        )
        if otel_cm:
            otel_cm.__enter__()
        try:
            yield extra
        finally:
            if otel_cm:
                otel_cm.__exit__(None, None, None)
            self.events.append(
                TraceEvent(
                    seq=seq,
                    agent=agent,
                    step=step,
                    detail=extra.pop("detail", detail),
                    duration_ms=round((time.perf_counter() - started) * 1000, 2),
                    meta=extra,
                )
            )

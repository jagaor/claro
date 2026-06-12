"""Claro API server.

Run:  uvicorn server:app --reload
Then open http://127.0.0.1:8000
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from claro.config import WEB_DIR, settings
from claro.models import AnalyzeRequest, AnalyzeResponse, PlanRequest, PlanResponse
from claro.orchestrator import Orchestrator
from claro.safety import GuardrailViolation

app = FastAPI(
    title="Claro",
    description="Accessibility-first multi-agent reasoning over public-benefit rules "
    "(Microsoft Agents League — Reasoning Agents track).",
    version="1.0.0",
)

orchestrator = Orchestrator()


@app.get("/api/health")
def health() -> dict:
    return {
        "status": "ok",
        "mode": orchestrator.mode,
        "knowledge_backend": orchestrator.store.name,
        "programs_loaded": len(orchestrator.corpus),
        "jurisdictions": [j["id"] for j in orchestrator.jurisdictions()],
    }


@app.get("/api/meta")
def meta() -> dict:
    """Languages and jurisdictions the UI can offer."""
    from claro.knowledge.corpus import COMING_SOON

    return {
        "locales": ["en", "es"],
        "jurisdictions": orchestrator.jurisdictions(),
        "coming_soon": COMING_SOON,
    }


@app.post("/api/analyze", response_model=AnalyzeResponse)
def analyze(request: AnalyzeRequest) -> AnalyzeResponse:
    try:
        return orchestrator.analyze(
            request.narrative, request.locale, request.jurisdiction
        )
    except GuardrailViolation as violation:
        raise HTTPException(
            status_code=422,
            detail={"reason": violation.reason, "message": violation.user_message},
        )
    except KeyError:
        raise HTTPException(status_code=404, detail="Unknown jurisdiction")


@app.post("/api/plan", response_model=PlanResponse)
def plan(request: PlanRequest) -> PlanResponse:
    try:
        return orchestrator.plan(request.case_id, request.corrected_facts)
    except KeyError:
        raise HTTPException(status_code=404, detail="Unknown case id")


@app.get("/")
def index() -> FileResponse:
    return FileResponse(WEB_DIR / "index.html")


app.mount("/static", StaticFiles(directory=str(WEB_DIR)), name="static")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host=settings.host, port=settings.port)

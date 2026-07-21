"""SmartSched FastAPI giriş noktası."""

from __future__ import annotations

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from backend.config import settings
from backend.schemas.planner import PlannerRecommendRequest, PlannerRecommendResponse
from backend.services.artifact_loader import load_artifacts
from backend.services.llm_bridge import LLMInvitationService
from backend.services.planner_service import PlannerService

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger("smartsched.api")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("SmartSched backend başlatılıyor...")
    artifacts = load_artifacts()
    llm_service = LLMInvitationService()
    app.state.planner_service = PlannerService(artifacts=artifacts, llm_service=llm_service)
    logger.info("Artifacts ve servisler hazır.")
    yield
    logger.info("SmartSched backend kapatılıyor.")


app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": settings.app_name}


@app.post("/planner/recommend", response_model=PlannerRecommendResponse)
def planner_recommend(request: PlannerRecommendRequest) -> PlannerRecommendResponse:
    planner_service: PlannerService = app.state.planner_service
    try:
        return planner_service.recommend(request)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except RuntimeError as exc:
        logger.exception("Planner önerisi üretilemedi.")
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception("Beklenmeyen planner hatası.")
        raise HTTPException(
            status_code=500,
            detail="Toplantı önerisi oluşturulurken bir hata oluştu.",
        ) from exc


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "backend.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
    )

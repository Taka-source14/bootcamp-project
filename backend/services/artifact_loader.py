"""model.joblib ve preprocessor.joblib yükleme / üretim."""

from __future__ import annotations

import logging

import joblib
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier

from backend.config import ARTIFACTS_DIR, MODEL_PATH, PREPROCESSOR_PATH

logger = logging.getLogger(__name__)


class ArtifactBundle:
    def __init__(
        self,
        model: RandomForestClassifier,
        preprocessor: ColumnTransformer,
    ) -> None:
        self.model = model
        self.preprocessor = preprocessor


def artifacts_exist() -> bool:
    return MODEL_PATH.exists() and PREPROCESSOR_PATH.exists()


def build_artifacts_if_missing() -> None:
    if artifacts_exist():
        return

    logger.warning(
        "Artifacts bulunamadı (%s, %s). İlk çalıştırmada model eğitiliyor...",
        MODEL_PATH,
        PREPROCESSOR_PATH,
    )
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)

    from backend.scripts.build_artifacts import build_and_save_artifacts

    build_and_save_artifacts()

    if not artifacts_exist():
        raise FileNotFoundError(
            f"Artifacts oluşturulamadı. Beklenen: {MODEL_PATH}, {PREPROCESSOR_PATH}"
        )

    logger.info("Artifacts başarıyla oluşturuldu.")


def load_artifacts() -> ArtifactBundle:
    build_artifacts_if_missing()

    logger.info("Artifacts yükleniyor: %s", MODEL_PATH.parent)
    model = joblib.load(MODEL_PATH)
    preprocessor = joblib.load(PREPROCESSOR_PATH)
    return ArtifactBundle(model=model, preprocessor=preprocessor)

"""Carga e uso do modelo de machine learning embarcado no back-end."""
import hashlib
import json
import os
from pathlib import Path

import joblib
import pandas as pd

DEFAULT_MODEL_PATH = Path(__file__).parent / "model" / "model.joblib"
METADATA_NAME = "model_metadata.json"


class ModelIntegrityError(RuntimeError):
    """O arquivo do modelo não corresponde ao que foi registrado na exportação."""


class DefaultRiskModel:
    """Modelo de previsão de inadimplência pronto para uso."""

    def __init__(self, model_path: Path | None = None):
        self.path = Path(model_path or os.getenv("MODEL_PATH", DEFAULT_MODEL_PATH))
        self.metadata = self._read_metadata()
        self._verify_integrity()
        # joblib executa código ao carregar: só abrir depois de conferir o hash.
        self._estimator = joblib.load(self.path)

    def _read_metadata(self) -> dict:
        metadata_path = self.path.with_name(METADATA_NAME)
        return json.loads(metadata_path.read_text(encoding="utf-8"))

    def _verify_integrity(self) -> None:
        digest = hashlib.sha256(self.path.read_bytes()).hexdigest()
        if digest != self.metadata["sha256"]:
            raise ModelIntegrityError(f"Hash inesperado para o modelo {self.path.name}")

    @property
    def features(self) -> list[str]:
        return self.metadata["features"]

    @property
    def threshold(self) -> float:
        return self.metadata["threshold"]

    def predict(self, frame: pd.DataFrame):
        """Retorna a classe prevista para cada linha."""
        return self._estimator.predict(frame[self.features])

    def predict_probability(self, frame: pd.DataFrame):
        """Retorna a probabilidade de inadimplência para cada linha."""
        return self._estimator.predict_proba(frame[self.features])[:, 1]

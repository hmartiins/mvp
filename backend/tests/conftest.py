"""Fixtures compartilhadas entre os testes."""
from pathlib import Path

import pandas as pd
import pytest

from backend.model_service import DefaultRiskModel

HOLDOUT_PATH = Path(__file__).parent / "data" / "test_holdout.csv"
TARGET = "default"


@pytest.fixture(scope="session")
def model() -> DefaultRiskModel:
    """Modelo em avaliação (o embarcado ou o indicado em MODEL_PATH)."""
    return DefaultRiskModel()


@pytest.fixture(scope="session")
def holdout() -> tuple[pd.DataFrame, pd.Series]:
    """Conjunto de teste que o modelo não viu no treino."""
    frame = pd.read_csv(HOLDOUT_PATH)
    return frame.drop(columns=TARGET), frame[TARGET]

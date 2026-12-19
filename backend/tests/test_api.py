"""Testes de integração da API e da verificação de integridade."""
import shutil

import pytest

from backend.app import create_app
from backend.model_service import DefaultRiskModel, ModelIntegrityError
from backend.schemas import ClientData

VALID_CLIENT = ClientData.model_config["json_schema_extra"]["example"]


@pytest.fixture(scope="module")
def client(model):
    return create_app(model).test_client()


def test_front_end_is_served(client):
    for path in ("/", "/assets/styles.css", "/assets/script.js"):
        with client.get(path) as response:
            assert response.status_code == 200


def test_prediction(client):
    response = client.post("/api/predict", json=VALID_CLIENT)
    body = response.get_json()
    assert response.status_code == 200
    assert body["prediction"] == int(body["probability"] >= body["threshold"])


@pytest.mark.parametrize(
    "change", [{"AGE": 10}, {"PAY_0": 42}, {"LIMIT_BAL": "abc"}, {"SEX": 1}]
)
def test_invalid_input_is_rejected(client, change):
    response = client.post("/api/predict", json={**VALID_CLIENT, **change})
    assert response.status_code == 422


def test_tampered_model_is_not_loaded(model, tmp_path):
    shutil.copytree(model.path.parent, tmp_path, dirs_exist_ok=True)
    tampered = tmp_path / model.path.name
    tampered.write_bytes(tampered.read_bytes() + b"x")
    with pytest.raises(ModelIntegrityError):
        DefaultRiskModel(tampered)

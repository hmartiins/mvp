"""Portão de qualidade: um modelo que falhe aqui não deve ser implantado.

Para avaliar um modelo candidato antes de substituir o atual:
    MODEL_PATH=caminho/model.joblib pytest backend/tests/test_model.py
"""
import pytest
from sklearn.metrics import f1_score, precision_score, recall_score, roc_auc_score

# Valores mínimos aceitáveis no conjunto de teste (holdout).
MIN_ROC_AUC = 0.73    # ordena os clientes por risco bem acima do acaso (0,50)
MIN_RECALL = 0.50     # identifica pelo menos metade dos inadimplentes
MIN_PRECISION = 0.42  # quase o dobro da taxa base de inadimplência (cerca de 22%)
MIN_F1 = 0.48         # equilíbrio mínimo entre precisão e recall


@pytest.fixture(scope="module")
def outputs(model, holdout):
    """Calcula as predições uma única vez para todas as métricas."""
    features, target = holdout
    return target, model.predict(features), model.predict_probability(features)


@pytest.mark.parametrize(
    ("name", "metric", "minimum", "uses_probability"),
    [
        ("ROC AUC", roc_auc_score, MIN_ROC_AUC, True),
        ("recall", recall_score, MIN_RECALL, False),
        ("precisão", precision_score, MIN_PRECISION, False),
        ("F1", f1_score, MIN_F1, False),
    ],
)
def test_minimum_performance(outputs, name, metric, minimum, uses_probability):
    target, predictions, probabilities = outputs
    score = metric(target, probabilities if uses_probability else predictions)
    assert score >= minimum, f"{name} = {score:.4f}, abaixo do mínimo {minimum}"


def test_predictions_are_binary(outputs):
    _, predictions, probabilities = outputs
    assert set(predictions) <= {0, 1}
    assert ((probabilities >= 0) & (probabilities <= 1)).all()


def test_model_does_not_use_sensitive_attributes(model):
    assert not {"ID", "SEX", "MARRIAGE"} & set(model.features)

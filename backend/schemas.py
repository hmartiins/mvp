"""Contratos de entrada e saída da API."""
from pydantic import BaseModel, ConfigDict, Field

MAX_AMOUNT = 10_000_000


def limit_field():
    return Field(..., gt=0, le=MAX_AMOUNT, description="Limite de crédito (NT$)")


def status_field(month: str):
    return Field(..., ge=-2, le=9, description=f"Situação do pagamento em {month}")


def bill_field(month: str):
    # A fatura pode ser negativa quando o cliente tem crédito a favor.
    return Field(..., ge=-MAX_AMOUNT, le=MAX_AMOUNT, description=f"Fatura de {month}")


def payment_field(month: str):
    return Field(..., ge=0, le=MAX_AMOUNT, description=f"Valor pago em {month}")


class ClientData(BaseModel):
    """Dados de um cliente, com os mesmos nomes de atributo usados no treino."""

    model_config = ConfigDict(
        extra="forbid",
        json_schema_extra={
            "example": {
                "LIMIT_BAL": 200000, "EDUCATION": 2, "AGE": 35,
                "PAY_0": 0, "PAY_2": 0, "PAY_3": 0, "PAY_4": 0, "PAY_5": 0, "PAY_6": 0,
                "BILL_AMT1": 40000, "BILL_AMT2": 38000, "BILL_AMT3": 36000,
                "BILL_AMT4": 34000, "BILL_AMT5": 32000, "BILL_AMT6": 30000,
                "PAY_AMT1": 3000, "PAY_AMT2": 3000, "PAY_AMT3": 3000,
                "PAY_AMT4": 3000, "PAY_AMT5": 3000, "PAY_AMT6": 3000,
            }
        },
    )

    LIMIT_BAL: float = limit_field()
    EDUCATION: int = Field(..., ge=1, le=4, description="Escolaridade (1 a 4)")
    AGE: int = Field(..., ge=18, le=100, description="Idade")

    PAY_0: int = status_field("setembro")
    PAY_2: int = status_field("agosto")
    PAY_3: int = status_field("julho")
    PAY_4: int = status_field("junho")
    PAY_5: int = status_field("maio")
    PAY_6: int = status_field("abril")

    BILL_AMT1: float = bill_field("setembro")
    BILL_AMT2: float = bill_field("agosto")
    BILL_AMT3: float = bill_field("julho")
    BILL_AMT4: float = bill_field("junho")
    BILL_AMT5: float = bill_field("maio")
    BILL_AMT6: float = bill_field("abril")

    PAY_AMT1: float = payment_field("setembro")
    PAY_AMT2: float = payment_field("agosto")
    PAY_AMT3: float = payment_field("julho")
    PAY_AMT4: float = payment_field("junho")
    PAY_AMT5: float = payment_field("maio")
    PAY_AMT6: float = payment_field("abril")


class Prediction(BaseModel):
    """Resultado da classificação."""

    prediction: int = Field(..., description="1 para inadimplência prevista, 0 caso contrário")
    label: str
    probability: float = Field(..., description="Probabilidade estimada de inadimplência")
    threshold: float = Field(..., description="Limiar de decisão do modelo")

"""API Flask que serve o modelo e o front-end da aplicação."""
from pathlib import Path

import pandas as pd
from flask import send_from_directory
from flask_openapi3 import Info, OpenAPI, Tag

from backend.model_service import DefaultRiskModel
from backend.schemas import ClientData, Prediction

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"
LABELS = {0: "Baixo risco de inadimplência", 1: "Alto risco de inadimplência"}

prediction_tag = Tag(name="Predição", description="Classificação de risco de inadimplência")


def create_app(model: DefaultRiskModel | None = None) -> OpenAPI:
    """Cria a aplicação e carrega o modelo uma única vez."""
    app = OpenAPI(
        __name__,
        info=Info(title="Risco de inadimplência", version="1.0.0"),
        static_folder=str(FRONTEND_DIR),
        static_url_path="/assets",
    )
    risk_model = model or DefaultRiskModel()

    @app.get("/")
    def index():
        return send_from_directory(FRONTEND_DIR, "index.html")

    @app.post("/api/predict", tags=[prediction_tag], responses={200: Prediction})
    def predict(body: ClientData):
        """Classifica um cliente. Os dados não são armazenados nem registrados em log."""
        frame = pd.DataFrame([body.model_dump()])
        prediction = int(risk_model.predict(frame)[0])
        return Prediction(
            prediction=prediction,
            label=LABELS[prediction],
            probability=float(risk_model.predict_probability(frame)[0]),
            threshold=risk_model.threshold,
        ).model_dump()

    @app.after_request
    def add_security_headers(response):
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Cache-Control"] = "no-store"
        return response

    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=5000)

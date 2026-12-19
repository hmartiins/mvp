# MVP: previsão de inadimplência no cartão de crédito

Classificador que estima se um cliente de cartão de crédito vai ficar inadimplente no mês seguinte, servido por uma aplicação full stack.

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/SEU_USUARIO/SEU_REPOSITORIO/blob/main/notebook/mvp_inadimplencia_cartao.ipynb)

## Estrutura

```
notebook/   notebook com a construção do modelo
data/       cópia do dataset
backend/    API Flask, modelo embarcado e testes
frontend/   HTML, CSS e JavaScript
docs/       reflexão de segurança e roteiro do vídeo
```

## Como executar

Requer Python 3.11, 3.12 ou 3.13.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m backend.app
```

- Aplicação: http://127.0.0.1:5000
- Documentação da API (Swagger): http://127.0.0.1:5000/openapi/swagger

No macOS, se a porta 5000 estiver ocupada pelo AirPlay, desative o "Receptor AirPlay" ou mude a porta em `backend/app.py`.

## Testes

```bash
pytest -v
```

| Métrica (teste) | Mínimo exigido | Modelo atual |
|---|---|---|
| ROC AUC | 0,73 | 0,753 |
| Recall | 0,50 | 0,559 |
| Precisão | 0,42 | 0,482 |
| F1 | 0,48 | 0,518 |

Os testes também rodam no GitHub Actions a cada *push*.

## Como substituir o modelo

1. Execute o notebook e baixe `model.joblib` e `model_metadata.json` da pasta `artifacts/` para uma pasta separada.
2. Teste o candidato: `MODEL_PATH=caminho/model.joblib pytest backend/tests/test_model.py`
3. Só se passar, copie os dois arquivos para `backend/model/`.

A comparação usa o mesmo conjunto de teste (`backend/tests/data/test_holdout.csv`). Se a preparação dos dados ou a separação mudar, atualize também esse arquivo.

## Dataset

YEH, I-C. *Default of Credit Card Clients*. UCI Machine Learning Repository, 2009. https://doi.org/10.24432/C55S3H (licença CC BY 4.0).

O notebook lê o CSV de um [espelho no GitHub](https://github.com/robertofranceschi/Default-Credit-Card-Prediction), fixado em um *commit*. Para usar a cópia deste repositório, troque `DATA_URL` pela URL *raw* de `data/default_credit_card_clients.csv`.

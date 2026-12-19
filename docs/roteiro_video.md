# Roteiro do vídeo (até 3 minutos)

Antes de gravar: rode a aplicação, deixe o navegador em `http://127.0.0.1:5000`, o notebook aberto no Colab (já executado) e um terminal na pasta do projeto.

| Tempo | Na tela | O que falar |
|---|---|---|
| 0:00–0:20 | Tela da aplicação | "Meu MVP prevê se um cliente de cartão de crédito vai ficar inadimplente no mês seguinte. Usei o dataset Default of Credit Card Clients, da UCI, com 30 mil clientes." |
| 0:20–1:05 | Notebook: classes, pipelines e tabela de comparação | "São 22% de inadimplentes, então a acurácia engana. Comparei KNN, Árvore, Naive Bayes e SVM com pipelines, validação cruzada e busca em grade, otimizando ROC AUC. A Árvore venceu, por pouco." |
| 1:05–1:25 | Notebook: limiar e matriz de confusão | "Ajustando o limiar no treino, o recall no teste foi de 34% para 56%, com perda de precisão. É uma troca consciente." |
| 1:25–2:15 | Aplicação: "Cliente em dia" e "Cliente com atrasos", clicando em Classificar | "O front-end envia os dados para uma API Flask, que carrega o modelo uma vez e devolve a classe e a probabilidade." |
| 2:15–2:40 | Terminal: `pytest -v` | "O teste exige valores mínimos de ROC AUC, recall, precisão e F1. Um modelo novo que não atinja esses valores não passa." |
| 2:40–2:55 | `docs/seguranca.md` | "Removi sexo e estado civil, não armazeno os dados enviados, valido as entradas e confiro a integridade do modelo." |

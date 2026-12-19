# Desenvolvimento de software seguro aplicado ao problema

Um modelo de risco de crédito lida com dados pessoais e financeiros, e sua saída pode afetar a vida de uma pessoa. No Brasil, o tratamento desses dados está sujeito à LGPD (Lei nº 13.709/2018).

## O que o MVP já faz

| Prática | Como foi aplicada |
|---|---|
| Minimização de dados | `SEX` e `MARRIAGE` saem antes do treino e a API rejeita campos extras. |
| Supressão de identificador | `ID` é descartado e não é pedido na tela. |
| Validação de entrada | Pydantic confere tipo e faixa de cada campo e responde 422 ao que estiver fora. |
| Não retenção | Os dados enviados não são gravados nem registrados em log, e as respostas usam `Cache-Control: no-store`. |
| Integridade do modelo | O hash SHA-256 é conferido antes do `joblib.load`, que pode executar código de um arquivo adulterado. |
| Saída segura no front-end | Os textos são inseridos com `textContent`, o que evita injeção de HTML. |
| Cabeçalhos HTTP | `nosniff`, bloqueio de *frames* e `no-referrer`. |
| Dependências fixadas | As principais versões estão definidas em `requirements.txt`. |
| Exposição local | O servidor escuta apenas em `127.0.0.1`, sem modo de depuração. |

**Limite do hash:** ele detecta corrupção ou troca acidental. Como o hash fica ao lado do modelo, quem puder alterar os dois arquivos passa pela verificação. Em produção, o hash deveria vir de um registro de modelos com acesso controlado ou o arquivo deveria ser assinado.

## Anonimização em uma versão com dados reais

O dataset da UCI é público e não traz nomes nem documentos. Com dados de uma instituição, antes de qualquer análise seria necessário:

- **Supressão:** remover nome, CPF, número do cartão, endereço e contato.
- **Pseudonimização:** trocar o identificador do cliente por um código gerado com chave secreta (HMAC), com a chave guardada separadamente. Dados pseudonimizados continuam sendo dados pessoais para a LGPD.
- **Generalização:** usar faixas de idade, limite e valores no lugar de números exatos, medindo o efeito no desempenho.
- **k-anonimato:** garantir que cada combinação de quase-identificadores (idade, escolaridade, limite) apareça em pelo menos *k* registros.
- **Privacidade diferencial:** adicionar ruído controlado a estatísticas compartilhadas.

## O que faltaria para produção

- HTTPS, autenticação, autorização por perfil e limite de requisições. Sem limite, a API pode ser consultada em massa para copiar o modelo ou inferir dados do treino.
- Trilha de auditoria com versão do modelo e resultado, sem gravar os dados pessoais em claro.
- Revisão humana. A LGPD (art. 20) dá ao titular o direito de pedir revisão de decisões tomadas apenas por tratamento automatizado.
- Explicação do resultado ao cliente e ao analista.
- Auditoria de viés por idade e escolaridade.
- Proteção contra envenenamento dos dados de retreino e verificação de vulnerabilidades nas dependências.

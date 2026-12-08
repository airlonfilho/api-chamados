# Testes do CRUD de chamados

Roteiro executado em 7 de dezembro de 2026 pela Swagger UI (`/apidocs/`) no Firefox, com os botões **Try it out** e **Execute** acionados via WebDriver. O servidor iniciou com a memória vazia e permaneceu em execução durante os testes. Os IDs `1` e `2` foram obtidos das respostas de cadastro.

Na primeira abertura, o navegador registrou o erro de JavaScript `None is not defined` na inicialização do Flasgger. Após corrigir a configuração e reiniciar o servidor, a Swagger UI carregou as seis operações e a especificação Swagger 2.0 respondeu com `200` em `/apispec_1.json`.

## Resultados

| Passo | Operação executada | Resultado esperado | Status e resultado observados | Conclusão |
| --- | --- | --- | --- | --- |
| 1 | `GET /chamados` | `200` e lista vazia. | `200` com o corpo `[]`. | Sucesso |
| 2 | `POST /chamados` duas vezes | `201` nos dois cadastros, IDs distintos e status `aberto`. | `201` nos dois cadastros. O chamado do Wi-Fi recebeu `id: 1` e o do teclado recebeu `id: 2`, ambos com status `aberto`. | Sucesso |
| 3 | `GET /chamados` | `200` com os dois chamados. | `200` com uma lista que contém os chamados `1` e `2` com os dados do cadastro. | Sucesso |
| 4 | `GET /chamados/1` e `GET /chamados/2` | `200` e os dados do chamado consultado. | `200` nas duas consultas. O ID `1` retornou o chamado do Wi-Fi e o ID `2` retornou o do teclado. | Sucesso |
| 5 | `PUT /chamados/1` | `200` com o primeiro chamado atualizado e o mesmo ID. | `200` com `id: 1` e os cinco campos enviados, incluindo status `em andamento` e prioridade `alta`. | Sucesso |
| 6 | `GET /chamados/1` e `GET /chamados/2` | `200` nas duas consultas, com o primeiro chamado atualizado e o segundo preservado. | `200` nas duas consultas. O chamado `1` retornou todos os valores da atualização. O chamado `2` retornou os mesmos dados do cadastro. | Sucesso |
| 7 | `DELETE /chamados/1` | `204` sem corpo. | `204` com zero bytes no corpo da resposta. | Sucesso |
| 8 | `GET /chamados/1` | `404` com mensagem JSON de chamado não encontrado. | `404` com `{"mensagem": "Chamado não encontrado"}`. | Sucesso |
| 9 | `GET /chamados` | `200` com apenas o segundo chamado. | `200` com uma lista que contém somente o chamado `2`. | Sucesso |
| 10 | `PUT /chamados/102`, `DELETE /chamados/102` e `GET /chamados` | `404` na atualização e na exclusão. A listagem deve continuar com o segundo chamado intacto. | `404` nas duas operações, ambas com `{"mensagem": "Chamado não encontrado"}`. A listagem retornou `200` com apenas o chamado `2` e todos os dados do cadastro. | Sucesso |

A rota inicial `GET /` também retornou `200` com `{"mensagem": "API de chamados em funcionamento"}` pela Swagger UI.

## JSON enviado

### Passo 2 — Cadastro do chamado do Wi-Fi

```json
{
  "titulo": "Wi-Fi instável no laboratório",
  "descricao": "A conexão cai durante as aulas.",
  "solicitante": "Marina",
  "prioridade": "media"
}
```

### Passo 2 — Cadastro do chamado do teclado

```json
{
  "titulo": "Teclado com falha no laboratório",
  "descricao": "Algumas teclas do computador 07 pararam de responder.",
  "solicitante": "Lucas",
  "prioridade": "baixa"
}
```

### Passo 5 — Atualização do chamado do Wi-Fi

```json
{
  "titulo": "Wi-Fi do laboratório em manutenção",
  "descricao": "A equipe está testando outro ponto de acesso.",
  "solicitante": "Marina Silva",
  "status": "em andamento",
  "prioridade": "alta"
}
```

### Passo 10 — Tentativa de atualizar o ID inexistente

O ID `102` foi escolhido depois de conferir os IDs retornados nos cadastros.

```json
{
  "titulo": "Cabos de rede para reposição",
  "descricao": "Os cabos do laboratório precisam ser repostos.",
  "solicitante": "Marina",
  "status": "aberto",
  "prioridade": "baixa"
}
```

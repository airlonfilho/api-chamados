# Registro de Testes Manuais — CRUD Persistido em SQLite (Swagger UI)

## 1. Cadastro de chamados e persistência após reinício da API
- **Operação executada:** `POST /chamados` (cadastro de dois chamados), reinício do servidor Flask e consulta via `GET /chamados` e `GET /chamados/{id}`
- **JSON enviado (Chamado 1):**
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```
- **JSON enviado (Chamado 2):**
```json
{
  "titulo": "Projetor sem sinal",
  "descricao": "O projetor da sala 2 não exibe imagem pelo cabo HDMI.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```
- **Resultado esperado:** Status `201` com `"status": "aberto"` em ambos os cadastros; após reiniciar a API, `GET /chamados` retorna `200` com os registros preservados e `GET /chamados/{id}` retorna `200` para cada ID criado.
- **Status e resultado observados:** Status `201` na criação de ambos os chamados com `"status": "aberto"`; após reiniciar o Flask, os registros continuaram salvos no SQLite e foram consultados com sucesso (`200`) na listagem e por ID.
- **Indicação de sucesso ou falha:** Sucesso.

## 2. Atualização de chamado e persistência após reinício
- **Operação executada:** `PUT /chamados/{id_1}`, reinício do servidor Flask e consulta via `GET /chamados/{id_1}` e `GET /chamados/{id_2}`
- **JSON enviado:**
```json
{
  "titulo": "Impressora sem conexão - atualizado",
  "descricao": "Cabo de rede substituído e teste realizado.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em andamento"
}
```
- **Resultado esperado:** Status `200` na atualização, preservando o ID; após reiniciar a API, `GET /chamados/{id_1}` exibe os dados atualizados (`200`) e `GET /chamados/{id_2}` permanece inalterado (`200`).
- **Status e resultado observados:** Status `200` na atualização; após reiniciar a API, o primeiro chamado manteve os valores atualizados e o segundo permaneceu sem alterações.
- **Indicação de sucesso ou falha:** Sucesso.

## 3. Exclusão de chamado e persistência após reinício
- **Operação executada:** `DELETE /chamados/{id_1}`, reinício do servidor Flask, `GET /chamados/{id_1}` e `GET /chamados`
- **Resultado esperado:** Status `204` sem corpo na exclusão; após reiniciar a API, `GET /chamados/{id_1}` retorna `404` com mensagem JSON e `GET /chamados` retorna `200` apenas com o segundo chamado.
- **Status e resultado observados:** Status `204` sem corpo na remoção; após reiniciar a API, consultar o ID excluído retornou `404` e a listagem exibiu apenas o segundo chamado.
- **Indicação de sucesso ou falha:** Sucesso.

## 4. Consulta, atualização e exclusão de ID inexistente
- **Operação executada:** `GET /chamados/9999`, `PUT /chamados/9999` e `DELETE /chamados/9999`
- **Resultado esperado:** Status `404` em todas as operações com ID inexistente, sem alterar os registros existentes no banco.
- **Status e resultado observados:** Status `404` em `GET`, `PUT` e `DELETE` para ID inexistente, preservando o registro restante no banco.
- **Indicação de sucesso ou falha:** Sucesso.

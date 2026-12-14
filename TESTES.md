# Registro de Testes — CRUD Persistido em SQLite

Testes executados em 14 de dezembro de 2026 por um cliente HTTP automatizado (`urllib.request`), com servidor Flask/Werkzeug local e banco SQLite temporário, sem utilizar o banco de desenvolvimento. Os reinícios encerraram o processo do servidor e iniciaram um novo processo usando o mesmo arquivo de banco. Os IDs `1` e `2` foram obtidos das respostas da API, sem pressupor a numeração.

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
- **Operação executada:** `GET /chamados/1002`, `PUT /chamados/1002` e `DELETE /chamados/1002` (ID calculado como o maior ID retornado + 1000; atualização enviada com o JSON da seção 2)
- **Resultado esperado:** Status `404` em todas as operações com ID inexistente, sem alterar os registros existentes no banco.
- **Status e resultado observados:** Status `404` em `GET`, `PUT` e `DELETE` para ID inexistente, preservando o registro restante no banco.
- **Indicação de sucesso ou falha:** Sucesso.

## 5. Inicialização e reinicialização do banco

- **Operação executada:** comando Flask `init-db` em banco novo e, novamente, após cadastrar e atualizar chamados.
- **Resultado observado:** inicialização concluída sem erro; banco novo retornou `200` com `[]`; a segunda inicialização preservou integralmente os dois registros.
- **Conclusão:** Sucesso.

## 6. Validações de cadastro e atualização

- **Operações executadas:** `POST /chamados` e `PUT /chamados/{id_2}` com JSON malformado, `null`, array, texto em vez de objeto e cada campo obrigatório ausente, nulo, vazio, composto apenas por espaços ou numérico.
- **Resultado observado:** todas as requisições retornaram `400` com mensagem JSON; o chamado existente permaneceu inalterado e nenhum cadastro inválido foi salvo.
- **Conclusão:** Sucesso.

## 7. Rota inicial e documentação

- **Operações executadas:** `GET /`, `GET /apidocs/` e `GET /apispec_1.json`.
- **Resultado observado:** todas retornaram `200`; o HTML do Swagger UI foi servido e a especificação Swagger 2.0 incluiu as seis operações da aplicação.
- **Limite da verificação:** não houve interação visual com o Swagger no navegador; as operações foram executadas pelo cliente HTTP automatizado.
- **Conclusão:** Sucesso.

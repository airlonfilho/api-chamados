# API de Chamados de Suporte

**Curso:** Análise e Desenvolvimento de Sistemas  
**Estudante:** ANTONIO AIRLON DA SILVA FILHO  
**Disciplina:** ADS0021

## Objetivo do projeto

Implementar o CRUD completo de chamados com persistência em SQLite utilizando Flask e `uv`, com documentação interativa via Flasgger (Swagger 2.0).

Os chamados contêm os campos `id`, `titulo`, `descricao`, `solicitante`, `prioridade` e `status`.

## Requisitos e instalação das dependências

- Python 3.12 ou superior.
- Gerenciador de pacotes `uv` instalado.

Após clonar o repositório, acesse a pasta do projeto e instale as dependências:

```bash
uv sync --locked
```

## Inicialização do banco de dados

Crie o banco SQLite em `instance/chamados.sqlite` a partir do arquivo `schema.sql`:

```bash
uv run flask --app app init-db
```

A inicialização pode ser executada novamente sem apagar registros existentes. A pasta `instance/` está no `.gitignore`, pois contém o banco local.

## Execução da aplicação

Inicie o servidor da API:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

A aplicação estará disponível em `http://localhost:5000`.

## Documentação Swagger

- [Swagger UI](http://localhost:5000/apidocs/) — documentação interativa para consultar e executar as operações.
- [Especificação JSON](http://localhost:5000/apispec_1.json) — especificação Swagger 2.0.

## Endpoints disponíveis

| Método | Rota | Comportamento | Respostas |
| --- | --- | --- | --- |
| `GET` | `/` | Verifica o funcionamento da API. | `200` |
| `POST` | `/chamados` | Cadastra um chamado no SQLite com status inicial `aberto`. | `201`, `400` |
| `GET` | `/chamados` | Lista os chamados persistidos ou retorna `[]` se não houver registros. | `200` |
| `GET` | `/chamados/{chamado_id}` | Consulta um chamado pelo ID. | `200`, `404` |
| `PUT` | `/chamados/{chamado_id}` | Atualiza os campos do chamado, preservando o ID. | `200`, `400`, `404` |
| `DELETE` | `/chamados/{chamado_id}` | Exclui o chamado e retorna uma resposta sem corpo. | `204`, `404` |

Utilize o `id` retornado no cadastro nas operações de consulta, atualização e exclusão. Campos obrigatórios devem ser textos não vazios.

## Exemplos de JSON

### Cadastro — `POST /chamados`

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

### Atualização — `PUT /chamados/{chamado_id}`

```json
{
  "titulo": "Impressora sem conexão - atualizado",
  "descricao": "Cabo de rede substituído e teste realizado.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em andamento"
}
```

## Registro dos testes

O registro das operações e dos resultados informados está em [TESTES.md](TESTES.md).

# API de Chamados de Suporte

**Estudante** — ANTONIO AIRLON DA SILVA FILHO

## Objetivo

Cadastrar, listar, consultar, atualizar e excluir chamados de suporte usando Flask. Os chamados ficam em memória até o servidor ser reiniciado.

## Requisitos

- [uv](https://docs.astral.sh/uv/getting-started/installation/) instalado
- Python 3.12 ou superior (o uv pode baixar a versão certa automaticamente)

## Instalação das dependências

Instale as dependências na raiz do projeto.

```bash
uv sync --locked
```

Esse comando cria o ambiente virtual `.venv` e instala exatamente as versões registradas em `uv.lock`.

## Execução

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

A aplicação ficará disponível em `http://localhost:5000` (no Codespaces, abra a porta 5000 encaminhada).

## Endpoints

| Método | Rota | Resposta |
| --- | --- | --- |
| `GET` | `/` | `200` com a mensagem `API de chamados em funcionamento`. |
| `POST` | `/chamados` | `201` com o chamado criado, seu `id` e o `status` inicial `aberto`. |
| `GET` | `/chamados` | `200` com a lista de chamados ou `[]` se a lista estiver vazia. |
| `GET` | `/chamados/{chamado_id}` | `200` com o chamado correspondente ou `404` se o ID for inexistente. |
| `PUT` | `/chamados/{chamado_id}` | `200` com o chamado atualizado e o mesmo `id`, ou `404` se o ID for inexistente. |
| `DELETE` | `/chamados/{chamado_id}` | `204` sem corpo ou `404` se o ID for inexistente. |

Use o `id` retornado no cadastro para consultar, atualizar ou excluir um chamado. Um ID inexistente retorna `404` com `{"mensagem": "Chamado não encontrado"}`.

Envie `titulo`, `descricao`, `solicitante` e `prioridade` em JSON no `POST`. No `PUT`, envie esses quatro campos e `status`.

## Documentação e testes

- Swagger UI para consultar os exemplos e executar as rotas com **Try it out** e **Execute**. [Abrir Swagger UI](http://localhost:5000/apidocs/)
- Especificação Swagger 2.0 gerada pelo Flasgger. [Abrir especificação JSON](http://localhost:5000/apispec_1.json)
- Roteiro do CRUD com os dados enviados e as respostas observadas. [Consultar TESTES.md](TESTES.md)

## Exemplo de cadastro

```bash
curl -i -X POST http://localhost:5000/chamados \
  -H 'Content-Type: application/json' \
  -d '{
    "titulo": "Wi-Fi instável no laboratório",
    "descricao": "A conexão cai durante as aulas.",
    "solicitante": "Marina",
    "prioridade": "media"
  }'
```

O primeiro cadastro após iniciar o servidor retorna `201 Created` com o corpo abaixo.

```json
{
  "titulo": "Wi-Fi instável no laboratório",
  "descricao": "A conexão cai durante as aulas.",
  "solicitante": "Marina",
  "prioridade": "media",
  "id": 1,
  "status": "aberto"
}
```

Para consultar um chamado específico, troque `ID_DO_CHAMADO` pelo valor de `id` retornado no cadastro.

```bash
curl -i http://localhost:5000/chamados
curl -i http://localhost:5000/chamados/ID_DO_CHAMADO
```

## Estrutura do projeto

```
.
├── app.py           # Código da aplicação Flask
├── pyproject.toml   # Configuração do projeto e dependências
├── uv.lock          # Versões das dependências
├── .gitignore       # Arquivos ignorados pelo Git
├── TESTES.md        # Resultados do roteiro no Swagger UI
└── README.md        # Este arquivo
```

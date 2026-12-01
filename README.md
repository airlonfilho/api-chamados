# API de Chamados de Suporte

**Estudante** — ANTONIO AIRLON DA SILVA FILHO

## Objetivo

Cadastrar, listar e consultar chamados de suporte por identificador usando Flask. O `uv` gerencia o ambiente e as dependências. Os chamados ficam em memória até o servidor ser reiniciado.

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

| Método | Rota | Resposta JSON |
| --- | --- | --- |
| `GET` | `/` | `200` com a mensagem `API de chamados em funcionamento`. |
| `POST` | `/chamados` | `201` com os campos enviados, um `id` inteiro e único durante a execução e o `status` inicial `aberto`. |
| `GET` | `/chamados` | `200` com a lista de chamados ou `[]` se a lista estiver vazia. |
| `GET` | `/chamados/{id}` | `200` com o chamado correspondente ou `404` com `{"mensagem": "Chamado não encontrado"}` para um ID inexistente. |

As respostas usam `Content-Type: application/json`.

## Exemplo de cadastro

```bash
curl -i -X POST http://localhost:5000/chamados \
  -H 'Content-Type: application/json' \
  -d '{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }'
```

O primeiro cadastro após iniciar o servidor retorna `201 Created` com o corpo abaixo.

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "id": 1,
  "status": "aberto"
}
```

Para listar os chamados e consultar o chamado recém-criado, use os comandos abaixo.

```bash
curl -i http://localhost:5000/chamados
curl -i http://localhost:5000/chamados/1
```

## Estrutura do projeto

```
.
├── app.py           # Código da aplicação Flask
├── pyproject.toml   # Configuração do projeto e dependências
├── uv.lock          # Versões das dependências
├── .gitignore       # Arquivos ignorados pelo Git
└── README.md        # Este arquivo
```

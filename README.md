# API de Chamados de Suporte

**Estudante:** ANTONIO AIRLON DA SILVA FILHO

## Objetivo

Criar a estrutura inicial de uma API de chamados de suporte usando Flask, com o ambiente e as dependências gerenciados pelo [uv](https://docs.astral.sh/uv/). Nesta primeira etapa, a API tem só uma rota inicial (`GET /`) que confirma que ela está funcionando.

## Requisitos

- [uv](https://docs.astral.sh/uv/getting-started/installation/) instalado
- Python 3.12 ou superior (o uv pode baixar a versão certa automaticamente)

## Instalação das dependências

Na raiz do projeto, execute:

```bash
uv sync --locked
```

Esse comando cria o ambiente virtual `.venv` e instala exatamente as versões registradas em `uv.lock`.

## Execução

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

A aplicação ficará disponível em `http://localhost:5000` (no Codespaces, abra a porta 5000 encaminhada).

## Rota inicial

**Requisição:** `GET /`

```bash
curl -i http://localhost:5000/
```

**Resposta esperada:**

- Status: `200 OK`
- Cabeçalho: `Content-Type: application/json`
- Corpo:

```json
{
  "mensagem": "API de chamados em funcionamento"
}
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

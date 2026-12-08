from threading import Lock

from flask import Flask, request
from flasgger import Swagger

app = Flask(__name__)

# O Swagger UI espera um objeto na configuração de autenticação.
app.config["SWAGGER"] = {"auth": {}}

Swagger(
    app,
    template={
        "swagger": "2.0",
        "info": {
            "title": "API de Chamados de Suporte",
            "version": "0.1.0",
            "description": "Projeto da disciplina ADS0021.",
        },
        "consumes": ["application/json"],
        "produces": ["application/json"],
        "definitions": {
            "Chamado": {
                "type": "object",
                "properties": {
                    "id": {"type": "integer", "example": 1},
                    "titulo": {"type": "string", "example": "Wi-Fi instável no laboratório"},
                    "descricao": {"type": "string", "example": "A conexão cai durante as aulas."},
                    "solicitante": {"type": "string", "example": "Marina"},
                    "status": {"type": "string", "example": "aberto"},
                    "prioridade": {"type": "string", "example": "media"},
                },
            },
        },
    },
)

# Os chamados ficam em memória enquanto a API está em execução.
chamados = []
proximo_id = 1
bloqueio_chamados = Lock()
CAMPOS_EDITAVEIS = ("titulo", "descricao", "solicitante", "status", "prioridade")


@app.get("/")
def inicio():
    """Verificar se a API está funcionando
    Retorna uma mensagem para confirmar que a API está no ar.
    ---
    tags: [Sistema]
    responses:
      200:
        description: API de chamados em funcionamento.
    """
    return {
        "mensagem": "API de chamados em funcionamento"
    }


@app.post("/chamados")
def create_chamado():
    """Cadastrar chamado
    Cadastra um chamado de suporte com um novo ID e o status inicial aberto.
    ---
    tags: [Chamados]
    parameters:
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, prioridade]
          properties:
            titulo:
              type: string
              example: Wi-Fi instável no laboratório
            descricao:
              type: string
              example: A conexão cai durante as aulas.
            solicitante:
              type: string
              example: Marina
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado cadastrado com ID e status aberto.
        schema:
          $ref: '#/definitions/Chamado'
      400:
        description: O corpo deve conter um objeto JSON válido.
      415:
        description: Envie o corpo com Content-Type application/json.
    """
    global proximo_id

    chamado = request.get_json()
    if not isinstance(chamado, dict):
        return {"mensagem": "Envie os dados do chamado em um objeto JSON"}, 400

    with bloqueio_chamados:
        chamado["id"] = proximo_id
        chamado["status"] = "aberto"
        chamados.append(chamado)
        proximo_id += 1

    return chamado, 201


@app.get("/chamados")
def get_chamados():
    """Listar chamados
    Retorna os chamados cadastrados em memória, em uma lista que pode estar vazia.
    ---
    tags: [Chamados]
    responses:
      200:
        description: Lista de chamados. Retorna um array vazio quando não há registros.
        schema:
          type: array
          items:
            $ref: '#/definitions/Chamado'
    """
    with bloqueio_chamados:
        return chamados.copy(), 200


@app.get("/chamados/<int:chamado_id>")
def get_chamados_by_id(chamado_id):
    """Consultar chamado pelo ID
    Busca um chamado de suporte pelo identificador retornado no cadastro.
    ---
    tags: [Chamados]
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado.
    responses:
      200:
        description: Chamado encontrado.
        schema:
          $ref: '#/definitions/Chamado'
      404:
        description: Chamado não encontrado.
    """
    with bloqueio_chamados:
        for chamado in chamados:
            if chamado["id"] == chamado_id:
                return chamado, 200

    return {"mensagem": "Chamado não encontrado"}, 404


@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    """Atualizar chamado
    Atualiza título, descrição, solicitante, status e prioridade e mantém o ID do chamado.
    ---
    tags: [Chamados]
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado.
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, status, prioridade]
          properties:
            titulo:
              type: string
              example: Wi-Fi do laboratório em manutenção
            descricao:
              type: string
              example: A equipe está testando outro ponto de acesso.
            solicitante:
              type: string
              example: Marina Silva
            status:
              type: string
              example: em andamento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado atualizado com o mesmo ID.
        schema:
          $ref: '#/definitions/Chamado'
      400:
        description: Envie um objeto JSON com os cinco campos editáveis.
      404:
        description: Chamado não encontrado.
    """
    dados = request.get_json(silent=True)

    with bloqueio_chamados:
        for indice, chamado in enumerate(chamados):
            if chamado["id"] != chamado_id:
                continue

            if not isinstance(dados, dict) or not all(
                campo in dados for campo in CAMPOS_EDITAVEIS
            ):
                return {"mensagem": "Envie os cinco campos editáveis em JSON"}, 400

            alteracoes = {campo: dados[campo] for campo in CAMPOS_EDITAVEIS}
            atualizado = {**chamado, **alteracoes}
            chamados[indice] = atualizado
            return atualizado, 200

    return {"mensagem": "Chamado não encontrado"}, 404


@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    """Excluir chamado
    Remove o chamado da lista em memória pelo identificador informado.
    ---
    tags: [Chamados]
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado.
    responses:
      204:
        description: Chamado excluído com sucesso. A resposta tem corpo vazio.
      404:
        description: Chamado não encontrado.
    """
    with bloqueio_chamados:
        for indice, chamado in enumerate(chamados):
            if chamado["id"] == chamado_id:
                chamados.pop(indice)
                return "", 204

    return {"mensagem": "Chamado não encontrado"}, 404

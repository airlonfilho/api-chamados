from flask import Flask, request
from flasgger import Swagger
from pathlib import Path
from db import init_app, get_db

app = Flask(__name__)

# criar uma pasta para salvar o banco de dados
Path(app.instance_path).mkdir(parents=True, exist_ok=True)
# colocar o nome dessa pasta + arquivo de bd no config["DATABASE"]
app.config["DATABASE"] = str(Path(app.instance_path) / "chamados.sqlite")
# iniciar a nossa aplicação registrando o banco de dados
init_app(app)

# Criar a interface de documentação da API
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de chamados",
        "version": "0.1",
        "description": "Projeto da disciplina ADS0021"
    }
})


def validar_dados(dados, campos):
    if not isinstance(dados, dict):
        return "Envie um objeto JSON"
    for campo in campos:
        valor = dados.get(campo, None)
        if not isinstance(valor, str) or not valor.strip():
            return f"O campo {campo} está vazio. Por favor, preencha"
    return None


"""
ROTAS da aplicação:
"""


@app.get("/")
def inicio():
    """Rota inicial da aplicação
    Verifica se a API está em funcionamento.
    ---
    responses:
      200:
        description: API em funcionamento
    """
    return {
        "mensagem": "API de chamados em funcionamento"
    }


@app.post("/chamados")
def create_chamado():
    """Cadastrar chamado
    Esta rota cadastra os chamados no banco de dados SQLite.
    ---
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
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado criado
      400:
        description: Dados inválidos ou campo obrigatório vazio
    """
    dados = request.get_json(silent=True)
    # validar os dados
    erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "prioridade"])

    if erro:
        return {"mensagem": erro}, 400

    # salvar no banco de dados
    db = get_db()

    with db:
        cursor = db.execute(
            "INSERT INTO chamados (titulo, descricao, solicitante, prioridade) "
            "VALUES (?, ?, ?, ?)",
            (
                dados["titulo"].strip(),
                dados["descricao"].strip(),
                dados["solicitante"].strip(),
                dados["prioridade"].strip(),
            )
        )

    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (cursor.lastrowid,)
    ).fetchone()

    return dict(chamado), 201


@app.get("/chamados")
def get_chamados():
    """Listar chamados
    Consulta o banco de dados e retorna todos os chamados cadastrados.
    ---
    responses:
      200:
        description: Lista de chamados
    """
    db = get_db()
    linhas = db.execute("SELECT * FROM chamados").fetchall()
    return [dict(linha) for linha in linhas], 200


@app.get("/chamados/<int:chamado_id>")
def get_chamados_by_id(chamado_id):
    """Consultar chamado por ID
    Retorna o chamado correspondente ao ID informado.
    ---
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
    responses:
      200:
        description: Chamado encontrado
      404:
        description: Chamado não encontrado
    """
    db = get_db()
    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (chamado_id,)
    ).fetchone()

    if chamado is None:
        return {"mensagem": "Chamado não encontrado"}, 404

    return dict(chamado), 200


@app.put("/chamados/<int:chamado_id>")
def update_chamados(chamado_id):
    """Atualizar chamado
    Atualiza título, descrição, solicitante, prioridade e status preservando o ID.
    ---
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitante, status, prioridade]
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora não aparece na rede.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em andamento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado atualizado
      400:
        description: Dados inválidos ou campo obrigatório vazio
      404:
        description: Chamado não encontrado
    """
    dados = request.get_json(silent=True)
    erro = validar_dados(
        dados,
        ["titulo", "descricao", "solicitante", "prioridade", "status"]
    )

    if erro:
        return {"mensagem": erro}, 400

    db = get_db()
    chamado_existente = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (chamado_id,)
    ).fetchone()

    if chamado_existente is None:
        return {"mensagem": "Chamado não encontrado"}, 404

    with db:
        db.execute(
            "UPDATE chamados "
            "SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ? "
            "WHERE id = ?",
            (
                dados["titulo"].strip(),
                dados["descricao"].strip(),
                dados["solicitante"].strip(),
                dados["prioridade"].strip(),
                dados["status"].strip(),
                chamado_id,
            )
        )

    chamado_atualizado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (chamado_id,)
    ).fetchone()

    return dict(chamado_atualizado), 200


@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    """Excluir chamado
    Exclui um chamado do banco de dados sem retornar corpo.
    ---
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: Identificador do chamado
    responses:
      204:
        description: Chamado removido com sucesso
      404:
        description: Chamado não encontrado
    """
    db = get_db()
    chamado_existente = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (chamado_id,)
    ).fetchone()

    if chamado_existente is None:
        return {"mensagem": "Chamado não encontrado"}, 404

    with db:
        db.execute(
            "DELETE FROM chamados WHERE id = ?",
            (chamado_id,)
        )

    return "", 204
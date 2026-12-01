from flask import Flask, request

app = Flask(__name__)

""" Variaveis para salvar os dados do chamado """
chamados = []
proximo_id = 1

"""
ROTAS da aplicação:
"""

@app.get("/")
def inicio():
    """ Rota incial da aplicação"""
    return {
        "mensagem": "API de chamados em funcionamento"
    }

@app.post("/chamados")
def create_chamado():
    """ salva o chamado """

    """ declara as variaveis globais"""
    global chamados
    global proximo_id

    chamado = request.get_json()

    chamado["id"] = proximo_id
    chamado["status"] = "aberto"
    chamados.append(chamado)
    proximo_id += 1

    return chamado, 201

@app.get("/chamados")
def get_chamados():
    global chamados
    return chamados

@app.get("/chamados/<int:chamado_id>")
def get_chamados_by_id(chamado_id):
    """retorna o chamado que tem id == chamado_id"""
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {"mensagem": "Chamado não encontrado"}, 404

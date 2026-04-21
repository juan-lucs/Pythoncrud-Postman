from flask import Flask, request, jsonify
from codigo.banco import criar_tabela
from codigo.funcoes import cadastrar, listar, atualizar, deletar
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

criar_tabela()


@app.route("/usuarios", methods=["POST"])
def criar_usuario():
    try:
        dados = request.get_json()

        if not dados:
            return jsonify({"erro": "JSON inválido"}), 400

        if not dados.get("nome") or not dados.get("email"):
            return jsonify({"erro": "Nome e email são obrigatórios"}), 400

        resultado = cadastrar(dados["nome"], dados["email"])

        if "sucesso" in resultado:
            return jsonify({"mensagem": resultado}), 201
        else:
            return jsonify({"erro": resultado}), 400

    except Exception as e:
        return jsonify({"erro": str(e)}), 500


@app.route("/usuarios", methods=["GET"])
def listar_usuarios():
    try:
        usuarios = listar()

        lista = []
        for u in usuarios:
            lista.append({
                "id": u[0],
                "nome": u[1],
                "email": u[2],
                "criado_em": u[3]
            })

        return jsonify(lista), 200

    except Exception as e:
        return jsonify({"erro": str(e)}), 500


@app.route("/usuarios/<int:id>", methods=["PUT"])
def atualizar_usuario(id):
    try:
        dados = request.get_json()

        if not dados:
            return jsonify({"erro": "JSON inválido"}), 400

        resultado = atualizar(id, dados.get("nome"), dados.get("email"))

        if "sucesso" in resultado:
            return jsonify({"mensagem": resultado}), 200
        else:
            return jsonify({"erro": resultado}), 404

    except Exception as e:
        return jsonify({"erro": str(e)}), 500


@app.route("/usuarios/<int:id>", methods=["DELETE"])
def deletar_usuario(id):
    try:
        resultado = deletar(id)

        if "sucesso" in resultado:
            return jsonify({"mensagem": resultado}), 200
        else:
            return jsonify({"erro": resultado}), 404

    except Exception as e:
        return jsonify({"erro": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
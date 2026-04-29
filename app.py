from flask import Flask, render_template, request, redirect
import os

app = Flask(__name__)
ARQUIVO = "pessoas.txt"


def carregar_pessoas():
    pessoas = []
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            for i, linha in enumerate(f):
                dados = linha.strip().split(",")
                if len(dados) >= 3:
                    pessoas.append({
                        "id": i,
                        "nome": dados[0],
                        "sobrenome": dados[1],
                        "idade": dados[2]
                    })
    return pessoas


def salvar_pessoas(pessoas):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        for p in pessoas:
            f.write(f"{p['nome']},{p['sobrenome']},{p['idade']}\n")


@app.route("/")
def index():
    pessoas = carregar_pessoas()
    return render_template("index.html", pessoas=pessoas)


@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    pessoas = carregar_pessoas()

    nome = request.form["nome"].strip().title()
    sobrenome = request.form["sobrenome"].strip().title()
    idade = request.form["idade"].strip()

    if not idade.isdigit():
        return "Idade inválida! Digite apenas números."

    pessoas.append({
        "nome": nome,
        "sobrenome": sobrenome,
        "idade": idade
    })

    salvar_pessoas(pessoas)
    return redirect("/")


@app.route("/pessoa/<int:id>")
def ver_pessoa(id):
    pessoas = carregar_pessoas()

    if 0 <= id < len(pessoas):
        return render_template("pessoa.html", pessoa=pessoas[id])

    return "Pessoa não encontrada", 404


if __name__ == "__main__":
    app.run()
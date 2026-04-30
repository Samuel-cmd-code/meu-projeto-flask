from flask import Flask, render_template, request, redirect
import sqlite3
import os

app = Flask(__name__)
DB = "pessoas.db"

# 🔹 Criar banco automaticamente
def criar_banco():
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pessoas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            sobrenome TEXT,
            idade INTEGER
        )
    """)
    conn.commit()
    conn.close()

criar_banco()

# 🔹 Listar pessoas
def listar_pessoas():
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pessoas")
    dados = cursor.fetchall()
    conn.close()

    pessoas = []
    for p in dados:
        pessoas.append({
            "id": p[0],
            "nome": p[1],
            "sobrenome": p[2],
            "idade": p[3]
        })
    return pessoas

# 🔹 Página inicial
@app.route("/")
def index():
    pessoas = listar_pessoas()
    return render_template("index.html", pessoas=pessoas)

# 🔹 Cadastrar
@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    nome = request.form["nome"].strip().title()
    sobrenome = request.form["sobrenome"].strip().title()
    idade = request.form["idade"].strip()

    if not idade.isdigit():
        return "Idade inválida!"

    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO pessoas (nome, sobrenome, idade) VALUES (?, ?, ?)",
        (nome, sobrenome, idade)
    )
    conn.commit()
    conn.close()

    return redirect("/")

# 🔹 Excluir
@app.route("/excluir/<int:id>")
def excluir(id):
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM pessoas WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return redirect("/")

# 🔹 Editar (abrir)
@app.route("/editar/<int:id>")
def editar(id):
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pessoas WHERE id = ?", (id,))
    p = cursor.fetchone()
    conn.close()

    pessoa = {
        "id": p[0],
        "nome": p[1],
        "sobrenome": p[2],
        "idade": p[3]
    }

    return render_template("editar.html", pessoa=pessoa)

# 🔹 Atualizar
@app.route("/atualizar/<int:id>", methods=["POST"])
def atualizar(id):
    nome = request.form["nome"]
    sobrenome = request.form["sobrenome"]
    idade = request.form["idade"]

    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE pessoas 
        SET nome=?, sobrenome=?, idade=?
        WHERE id=?
    """, (nome, sobrenome, idade, id))

    conn.commit()
    conn.close()

    return redirect("/")

# 🚀 Render
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
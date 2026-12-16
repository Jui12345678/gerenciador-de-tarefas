from flask import Flask, render_template, request, redirect, url_for
from tarefas import carregar_tarefas, adicionar_tarefa

app = Flask(__name__)

@app.route("/")
def inicio():
    tarefas = carregar_tarefas()
    return render_template("index.html", tarefas=tarefas)


@app.route("/adicionar", methods=["POST"])
def adicionar():
    descricao = request.form.get("descricao", "").strip()

    if descricao:
        adicionar_tarefa(descricao)

    return redirect(url_for("inicio"))

if __name__ == "__main__":
    app.run(debug=True)
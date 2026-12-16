import json
from pathlib import Path

ARQUIVO_TAREFAS = Path("tarefas.json")


def carregar_tarefas():
    if not ARQUIVO_TAREFAS.exists():
        return []

    with open(ARQUIVO_TAREFAS, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def salvar_tarefas(tarefas):
    with open(ARQUIVO_TAREFAS, "w", encoding="utf-8") as arquivo:
        json.dump(tarefas, arquivo, ensure_ascii=False, indent=4)


def adicionar_tarefa(descricao):
    tarefas = carregar_tarefas()

    nova_tarefa = {
        "id": len(tarefas) + 1,
        "descricao": descricao,
        "concluida": False
    }

    tarefas.append(nova_tarefa)
    salvar_tarefas(tarefas)

    return tarefas
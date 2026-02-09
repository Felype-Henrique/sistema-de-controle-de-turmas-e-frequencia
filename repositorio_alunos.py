import csv
import os
from models import Aluno

ARQUIVO = os.path.join(os.path.dirname(__file__), "data", "alunos.csv")


def _garantir_diretorio():
    os.makedirs(os.path.dirname(ARQUIVO), exist_ok=True)


def carregar():
    _garantir_diretorio()
    alunos = []
    if not os.path.exists(ARQUIVO):
        return alunos
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        leitor = csv.DictReader(f)
        for linha in leitor:
            alunos.append(Aluno(linha["id"], linha["nome"], linha["email"]))
    return alunos


def salvar(alunos):
    _garantir_diretorio()
    with open(ARQUIVO, "w", encoding="utf-8", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=["id", "nome", "email"])
        escritor.writeheader()
        for a in alunos:
            escritor.writerow({"id": a.id, "nome": a.nome, "email": a.email})


def _proximo_id(alunos):
    if not alunos:
        return 1
    return max(a.id for a in alunos) + 1


def cadastrar(nome, email):
    alunos = carregar()
    novo_id = _proximo_id(alunos)
    aluno = Aluno(novo_id, nome, email)
    alunos.append(aluno)
    salvar(alunos)
    return aluno


def listar():
    return carregar()


def buscar_por_id(aluno_id):
    for a in carregar():
        if a.id == int(aluno_id):
            return a
    return None

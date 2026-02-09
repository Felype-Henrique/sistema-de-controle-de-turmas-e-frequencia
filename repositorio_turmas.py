import csv
import os
from models import Turma

ARQUIVO = os.path.join(os.path.dirname(__file__), "data", "turmas.csv")


def _garantir_diretorio():
    os.makedirs(os.path.dirname(ARQUIVO), exist_ok=True)


def carregar():
    _garantir_diretorio()
    turmas = []
    if not os.path.exists(ARQUIVO):
        return turmas
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        leitor = csv.DictReader(f)
        for linha in leitor:
            alunos_str = linha.get("alunos", "")
            if alunos_str:
                lista_alunos = [int(x) for x in alunos_str.split(";")]
            else:
                lista_alunos = []
            turmas.append(
                Turma(linha["codigo"], linha["nome"], linha["professor"], lista_alunos)
            )
    return turmas


def salvar(turmas):
    _garantir_diretorio()
    with open(ARQUIVO, "w", encoding="utf-8", newline="") as f:
        escritor = csv.DictWriter(
            f, fieldnames=["codigo", "nome", "professor", "alunos"]
        )
        escritor.writeheader()
        for t in turmas:
            alunos_str = ";".join(str(a) for a in t.lista_de_alunos)
            escritor.writerow(
                {
                    "codigo": t.codigo,
                    "nome": t.nome,
                    "professor": t.professor,
                    "alunos": alunos_str,
                }
            )


def cadastrar(codigo, nome, professor):
    turmas = carregar()
    for t in turmas:
        if t.codigo == codigo:
            return None
    turma = Turma(codigo, nome, professor)
    turmas.append(turma)
    salvar(turmas)
    return turma


def listar():
    return carregar()


def buscar_por_codigo(codigo):
    for t in carregar():
        if t.codigo == codigo:
            return t
    return None


def matricular_aluno(codigo_turma, aluno_id):
    turmas = carregar()
    for t in turmas:
        if t.codigo == codigo_turma:
            if aluno_id in t.lista_de_alunos:
                return False
            t.lista_de_alunos.append(aluno_id)
            salvar(turmas)
            return True
    return False


def alunos_da_turma(codigo_turma):
    turma = buscar_por_codigo(codigo_turma)
    if turma:
        return turma.lista_de_alunos
    return []

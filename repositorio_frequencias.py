import csv
import os
from models import RegistroFrequencia

ARQUIVO = os.path.join(os.path.dirname(__file__), "data", "frequencias.csv")


def _garantir_diretorio():
    os.makedirs(os.path.dirname(ARQUIVO), exist_ok=True)


def carregar():
    _garantir_diretorio()
    registros = []
    if not os.path.exists(ARQUIVO):
        return registros
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        leitor = csv.DictReader(f)
        for linha in leitor:
            registros.append(
                RegistroFrequencia(
                    linha["id"],
                    linha["turma_codigo"],
                    linha["aluno_id"],
                    linha["data"],
                    linha["presente"],
                )
            )
    return registros


def salvar(registros):
    _garantir_diretorio()
    with open(ARQUIVO, "w", encoding="utf-8", newline="") as f:
        escritor = csv.DictWriter(
            f, fieldnames=["id", "turma_codigo", "aluno_id", "data", "presente"]
        )
        escritor.writeheader()
        for r in registros:
            escritor.writerow(
                {
                    "id": r.id,
                    "turma_codigo": r.turma_codigo,
                    "aluno_id": r.aluno_id,
                    "data": r.data,
                    "presente": r.presente,
                }
            )


def _proximo_id(registros):
    if not registros:
        return 1
    return max(r.id for r in registros) + 1


def registrar(turma_codigo, aluno_id, data, presente):
    registros = carregar()
    novo_id = _proximo_id(registros)
    registro = RegistroFrequencia(novo_id, turma_codigo, aluno_id, data, presente)
    registros.append(registro)
    salvar(registros)
    return registro


def listar():
    return carregar()

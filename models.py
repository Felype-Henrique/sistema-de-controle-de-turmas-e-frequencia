class Aluno:
    def __init__(self, id, nome, email):
        self.id = int(id)
        self.nome = nome
        self.email = email

    def __str__(self):
        return f"[{self.id}] {self.nome} ({self.email})"


class Turma:
    def __init__(self, codigo, nome, professor, lista_de_alunos=None):
        self.codigo = codigo
        self.nome = nome
        self.professor = professor
        self.lista_de_alunos = lista_de_alunos if lista_de_alunos is not None else []

    def __str__(self):
        return f"[{self.codigo}] {self.nome} - Prof. {self.professor}"


class RegistroFrequencia:
    def __init__(self, id, turma_codigo, aluno_id, data, presente):
        self.id = int(id)
        self.turma_codigo = turma_codigo
        self.aluno_id = int(aluno_id)
        self.data = data
        self.presente = presente if isinstance(presente, bool) else presente == "True"

    def __str__(self):
        status = "Presente" if self.presente else "Ausente"
        return f"Turma {self.turma_codigo} | Aluno {self.aluno_id} | {self.data} | {status}"

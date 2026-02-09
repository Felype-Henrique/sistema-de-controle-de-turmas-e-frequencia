import repositorio_alunos
import repositorio_turmas
import repositorio_frequencias
import relatorios


def menu_turmas():
    while True:
        print("\n--- Menu Turmas ---")
        print("1. Cadastrar turma")
        print("2. Listar turmas")
        print("3. Matricular aluno em turma")
        print("4. Listar alunos de uma turma")
        print("0. Voltar")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            cadastrar_turma()
        elif opcao == "2":
            listar_turmas()
        elif opcao == "3":
            matricular_aluno()
        elif opcao == "4":
            listar_alunos_turma()
        elif opcao == "0":
            break
        else:
            print("Opcao invalida.")


def cadastrar_turma():
    codigo = input("Codigo da turma: ").strip()
    nome = input("Nome da turma: ").strip()
    professor = input("Professor: ").strip()

    if not codigo or not nome or not professor:
        print("Todos os campos sao obrigatorios.")
        return

    turma = repositorio_turmas.cadastrar(codigo, nome, professor)
    if turma:
        print(f"Turma cadastrada: {turma}")
    else:
        print("Ja existe uma turma com esse codigo.")


def listar_turmas():
    turmas = repositorio_turmas.listar()
    if not turmas:
        print("Nenhuma turma cadastrada.")
        return
    print("\n--- Turmas ---")
    for t in turmas:
        qtd = len(t.lista_de_alunos)
        print(f"  {t} | {qtd} aluno(s) matriculado(s)")


def matricular_aluno():
    codigo = input("Codigo da turma: ").strip()
    turma = repositorio_turmas.buscar_por_codigo(codigo)
    if not turma:
        print("Turma nao encontrada.")
        return

    alunos = repositorio_alunos.listar()
    if not alunos:
        print("Nenhum aluno cadastrado. Cadastre alunos primeiro.")
        return

    print("\nAlunos disponiveis:")
    for a in alunos:
        matriculado = " (ja matriculado)" if a.id in turma.lista_de_alunos else ""
        print(f"  {a}{matriculado}")

    aluno_id = input("ID do aluno para matricular: ").strip()
    try:
        aluno_id = int(aluno_id)
    except ValueError:
        print("ID invalido.")
        return

    aluno = repositorio_alunos.buscar_por_id(aluno_id)
    if not aluno:
        print("Aluno nao encontrado.")
        return

    if repositorio_turmas.matricular_aluno(codigo, aluno_id):
        print(f"Aluno {aluno.nome} matriculado na turma {turma.nome}.")
    else:
        print("Aluno ja esta matriculado nesta turma.")


def listar_alunos_turma():
    codigo = input("Codigo da turma: ").strip()
    turma = repositorio_turmas.buscar_por_codigo(codigo)
    if not turma:
        print("Turma nao encontrada.")
        return

    if not turma.lista_de_alunos:
        print(f"Nenhum aluno matriculado na turma {turma.nome}.")
        return

    print(f"\nAlunos da turma {turma.nome}:")
    for aluno_id in turma.lista_de_alunos:
        aluno = repositorio_alunos.buscar_por_id(aluno_id)
        if aluno:
            print(f"  {aluno}")
        else:
            print(f"  [ID {aluno_id}] Aluno nao encontrado")


def menu_alunos():
    while True:
        print("\n--- Menu Alunos ---")
        print("1. Cadastrar aluno")
        print("2. Listar alunos")
        print("0. Voltar")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            cadastrar_aluno()
        elif opcao == "2":
            listar_alunos()
        elif opcao == "0":
            break
        else:
            print("Opcao invalida.")


def cadastrar_aluno():
    nome = input("Nome do aluno: ").strip()
    email = input("Email do aluno: ").strip()

    if not nome or not email:
        print("Nome e email sao obrigatorios.")
        return

    aluno = repositorio_alunos.cadastrar(nome, email)
    print(f"Aluno cadastrado: {aluno}")


def listar_alunos():
    alunos = repositorio_alunos.listar()
    if not alunos:
        print("Nenhum aluno cadastrado.")
        return
    print("\n--- Alunos ---")
    for a in alunos:
        print(f"  {a}")



def menu_frequencia():
    while True:
        print("\n--- Menu Frequencia ---")
        print("1. Registrar frequencia (chamada)")
        print("0. Voltar")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            registrar_frequencia()
        elif opcao == "0":
            break
        else:
            print("Opcao invalida.")


def registrar_frequencia():
    codigo = input("Codigo da turma: ").strip()
    turma = repositorio_turmas.buscar_por_codigo(codigo)
    if not turma:
        print("Turma nao encontrada.")
        return

    if not turma.lista_de_alunos:
        print("Nenhum aluno matriculado nesta turma.")
        return

    data = input("Data da aula (dd/mm/aaaa): ").strip()
    if not data:
        print("Data e obrigatoria.")
        return

    print(f"\nRegistrando frequencia da turma {turma.nome} em {data}:")
    print("Para cada aluno, digite P (presente) ou A (ausente).")
    print()

    for aluno_id in turma.lista_de_alunos:
        aluno = repositorio_alunos.buscar_por_id(aluno_id)
        nome = aluno.nome if aluno else f"ID {aluno_id}"

        while True:
            resposta = input(f"  {nome}: [P/A] ").strip().upper()
            if resposta in ("P", "A"):
                presente = resposta == "P"
                repositorio_frequencias.registrar(codigo, aluno_id, data, presente)
                break
            else:
                print("    Digite P (presente) ou A (ausente).")

    print("Frequencia registrada com sucesso.")



def menu_relatorios():
    while True:
        print("\n--- Menu Relatorios ---")
        print("1. Frequencia de um aluno em uma turma")
        print("2. Frequencia da turma em uma data")
        print("3. Frequencia da turma em um periodo")
        print("0. Voltar")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            aluno_id = input("ID do aluno: ").strip()
            turma_codigo = input("Codigo da turma: ").strip()
            relatorios.exibir_frequencia_aluno(aluno_id, turma_codigo)
        elif opcao == "2":
            turma_codigo = input("Codigo da turma: ").strip()
            data = input("Data (dd/mm/aaaa): ").strip()
            relatorios.exibir_frequencia_turma_data(turma_codigo, data)
        elif opcao == "3":
            turma_codigo = input("Codigo da turma: ").strip()
            data_inicio = input("Data inicio (dd/mm/aaaa): ").strip()
            data_fim = input("Data fim (dd/mm/aaaa): ").strip()
            relatorios.exibir_frequencia_turma_periodo(turma_codigo, data_inicio, data_fim)
        elif opcao == "0":
            break
        else:
            print("Opcao invalida.")



def main():
    while True:
        print("\n=== Sistema de Controle de Turmas e Frequencia ===")
        print("1. Turmas")
        print("2. Alunos")
        print("3. Frequencia")
        print("4. Relatorios")
        print("0. Sair")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            menu_turmas()
        elif opcao == "2":
            menu_alunos()
        elif opcao == "3":
            menu_frequencia()
        elif opcao == "4":
            menu_relatorios()
        elif opcao == "0":
            print("Saindo do sistema. Ate logo!")
            break
        else:
            print("Opcao invalida.")


if __name__ == "__main__":
    main()

from datetime import datetime
import repositorio_frequencias
import repositorio_alunos
import repositorio_turmas


def frequencia_aluno_na_turma(aluno_id, turma_codigo):
    registros = repositorio_frequencias.carregar()
    filtrados = [
        r for r in registros
        if r.aluno_id == int(aluno_id) and r.turma_codigo == turma_codigo
    ]
    return filtrados


def frequencia_turma_por_data(turma_codigo, data):
    registros = repositorio_frequencias.carregar()
    filtrados = [
        r for r in registros
        if r.turma_codigo == turma_codigo and r.data == data
    ]
    return filtrados


def frequencia_turma_por_periodo(turma_codigo, data_inicio, data_fim):
    registros = repositorio_frequencias.carregar()
    dt_inicio = datetime.strptime(data_inicio, "%d/%m/%Y")
    dt_fim = datetime.strptime(data_fim, "%d/%m/%Y")

    filtrados = []
    for r in registros:
        if r.turma_codigo != turma_codigo:
            continue
        dt_registro = datetime.strptime(r.data, "%d/%m/%Y")
        if dt_inicio <= dt_registro <= dt_fim:
            filtrados.append(r)
    return filtrados


def calcular_percentual(registros):
    if not registros:
        return 0.0
    presentes = sum(1 for r in registros if r.presente)
    return (presentes / len(registros)) * 100


def exibir_frequencia_aluno(aluno_id, turma_codigo):
    aluno = repositorio_alunos.buscar_por_id(aluno_id)
    turma = repositorio_turmas.buscar_por_codigo(turma_codigo)
    if not aluno:
        print("Aluno nao encontrado.")
        return
    if not turma:
        print("Turma nao encontrada.")
        return

    registros = frequencia_aluno_na_turma(aluno_id, turma_codigo)
    if not registros:
        print(f"Nenhum registro de frequencia para {aluno.nome} na turma {turma.nome}.")
        return

    print(f"\nFrequencia de {aluno.nome} na turma {turma.nome}:")
    print("-" * 40)
    for r in registros:
        status = "Presente" if r.presente else "Ausente"
        print(f"  {r.data} - {status}")
    percentual = calcular_percentual(registros)
    print(f"\nTotal: {len(registros)} aula(s) | Presenca: {percentual:.1f}%")


def exibir_frequencia_turma_data(turma_codigo, data):
    turma = repositorio_turmas.buscar_por_codigo(turma_codigo)
    if not turma:
        print("Turma nao encontrada.")
        return

    registros = frequencia_turma_por_data(turma_codigo, data)
    if not registros:
        print(f"Nenhum registro de frequencia para a turma {turma.nome} em {data}.")
        return

    print(f"\nFrequencia da turma {turma.nome} em {data}:")
    print("-" * 50)
    for r in registros:
        aluno = repositorio_alunos.buscar_por_id(r.aluno_id)
        nome = aluno.nome if aluno else f"ID {r.aluno_id}"
        status = "Presente" if r.presente else "Ausente"
        print(f"  {nome} - {status}")
    percentual = calcular_percentual(registros)
    print(f"\nPresenca geral: {percentual:.1f}%")


def exibir_frequencia_turma_periodo(turma_codigo, data_inicio, data_fim):
    turma = repositorio_turmas.buscar_por_codigo(turma_codigo)
    if not turma:
        print("Turma nao encontrada.")
        return

    registros = frequencia_turma_por_periodo(turma_codigo, data_inicio, data_fim)
    if not registros:
        print(
            f"Nenhum registro de frequencia para a turma {turma.nome} "
            f"entre {data_inicio} e {data_fim}."
        )
        return

    print(f"\nFrequencia da turma {turma.nome} de {data_inicio} a {data_fim}:")
    print("-" * 50)


    por_aluno = {}
    for r in registros:
        if r.aluno_id not in por_aluno:
            por_aluno[r.aluno_id] = []
        por_aluno[r.aluno_id].append(r)

    for aluno_id, regs in por_aluno.items():
        aluno = repositorio_alunos.buscar_por_id(aluno_id)
        nome = aluno.nome if aluno else f"ID {aluno_id}"
        percentual = calcular_percentual(regs)
        presentes = sum(1 for r in regs if r.presente)
        print(f"  {nome}: {presentes}/{len(regs)} presenca(s) ({percentual:.1f}%)")

    percentual_geral = calcular_percentual(registros)
    print(f"\nPresenca geral da turma: {percentual_geral:.1f}%")

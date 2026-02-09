# Sistema de Controle de Turmas e Frequencia

## Descricao

O Sistema de Controle de Turmas e Frequencia e um sistema de linha de comando desenvolvido em Python para o gerenciamento de turmas, alunos e controle de frequencia em um ambiente academico. O sistema resolve o problema do acompanhamento manual de presenca em sala de aula, permitindo que professores e coordenadores cadastrem turmas, matriculem alunos, registrem chamadas e consultem relatorios de frequencia de forma organizada e persistente.

Todos os dados sao armazenados em arquivos CSV, dispensando a necessidade de um banco de dados externo.

## Principais Funcionalidades

- **Gerenciamento de Turmas**: cadastro de turmas com codigo, nome e professor responsavel.
- **Gerenciamento de Alunos**: cadastro de alunos com nome e e-mail, com ID gerado automaticamente.
- **Matricula**: vinculacao de alunos a turmas especificas, com verificacao de duplicidade.
- **Registro de Frequencia**: chamada por turma em uma data especifica, marcando cada aluno como presente (P) ou ausente (A).
- **Relatorios**:
  - Frequencia individual de um aluno em uma turma (com percentual de presenca).
  - Frequencia de toda a turma em uma data especifica.
  - Frequencia da turma em um periodo (intervalo de datas), com percentual por aluno e geral.

## Como Executar

### Pre-requisitos

- **Python 3.6 ou superior** instalado. Verifique com:
  ```
  python --version
  ```

> O projeto utiliza apenas modulos da biblioteca padrao do Python (`csv`, `os`, `datetime`), portanto **nao ha dependencias externas** para instalar.

### Passo a passo

1. **Clone o repositorio:**
   ```
   git clone https://github.com/Felype-Henrique/sistema-de-controle-de-turmas-e-frequencia.git
   cd sistema-de-controle-de-turmas-e-frequencia
   ```

2. **Execute o sistema:**
   ```
   python main.py
   ```

3. **Navegue pelos menus:**
   - O sistema apresenta um menu principal com as opcoes Turmas, Alunos, Frequencia, Relatorios e Sair.
   - Cada opcao leva a um submenu com as acoes disponiveis.
   - Os dados sao salvos automaticamente nos arquivos CSV dentro da pasta `data/`.

### Exemplo de uso

```
=== Sistema de Controle de Turmas e Frequencia ===
1. Turmas
2. Alunos
3. Frequencia
4. Relatorios
0. Sair
Escolha: 1

--- Menu Turmas ---
1. Cadastrar turma
2. Listar turmas
3. Matricular aluno em turma
4. Listar alunos de uma turma
0. Voltar
```

## Estrutura de Diretorios

```
LIPAE/
├── main.py                      # Ponto de entrada e menus do sistema
├── models.py                    # Classes de dominio (Aluno, Turma, RegistroFrequencia)
├── repositorio_alunos.py        # CRUD de alunos (leitura/escrita em CSV)
├── repositorio_turmas.py        # CRUD de turmas e matriculas (leitura/escrita em CSV)
├── repositorio_frequencias.py   # CRUD de registros de frequencia (leitura/escrita em CSV)
├── relatorios.py                # Funcoes de consulta e exibicao de relatorios
├── data/                        # Diretorio de dados persistentes
│   ├── alunos.csv               # Cadastro de alunos (id, nome, email)
│   ├── turmas.csv               # Cadastro de turmas (codigo, nome, professor, alunos)
│   └── frequencias.csv          # Registros de frequencia (id, turma, aluno, data, presente)
└── README.md                    # Documentacao do projeto
```

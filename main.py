import sqlite3

NOME_BANCO = "escola.db"


def conectar_banco():
    conexao = sqlite3.connect(NOME_BANCO)
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alunos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            idade INTEGER NOT NULL CHECK (idade > 0),
            nota REAL NOT NULL CHECK (nota >= 0 AND nota <= 10)
        )
    """)
    conexao.commit()
    return conexao, cursor


def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("Este campo não pode ficar vazio.")


def ler_inteiro(mensagem, minimo=1):
    while True:
        try:
            valor = int(input(mensagem))
            if valor >= minimo:
                return valor
            print(f"Digite um número maior ou igual a {minimo}.")
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")


def ler_nota(mensagem="Digite a nota do aluno (0 a 10): "):
    while True:
        try:
            nota = float(input(mensagem).replace(",", "."))
            if 0 <= nota <= 10:
                return nota
            print("Nota inválida! Digite uma nota entre 0 e 10.")
        except ValueError:
            print("Entrada inválida. Digite um número, por exemplo 8.5.")


def adicionar_aluno(cursor, conexao):
    print("\n--- CADASTRAR ALUNO ---")
    nome = ler_texto("Digite o nome do aluno: ")
    idade = ler_inteiro("Digite a idade do aluno: ")
    nota = ler_nota()
    cursor.execute(
        "INSERT INTO alunos (nome, idade, nota) VALUES (?, ?, ?)",
        (nome, idade, nota)
    )
    conexao.commit()
    print("Aluno cadastrado com sucesso!")


def listar_alunos(cursor):
    print("\n--- LISTA DE ALUNOS ---")
    cursor.execute("SELECT id, nome, idade, nota FROM alunos ORDER BY id")
    encontrou = False
    for aluno in cursor:
        encontrou = True
        print(f"ID: {aluno[0]} | Nome: {aluno[1]} | "
              f"Idade: {aluno[2]} | Nota: {aluno[3]:.2f}")
    if not encontrou:
        print("Nenhum aluno cadastrado.")


def buscar_aluno(cursor):
    print("\n--- BUSCAR ALUNO ---")
    nome = ler_texto("Digite o nome do aluno que deseja buscar: ")
    cursor.execute(
        """SELECT id, nome, idade, nota
           FROM alunos
           WHERE nome = ? COLLATE NOCASE
           ORDER BY id""",
        (nome,)
    )
    encontrou = False
    for aluno in cursor:
        encontrou = True
        print("\nAluno encontrado!")
        print(f"ID: {aluno[0]}")
        print(f"Nome: {aluno[1]}")
        print(f"Idade: {aluno[2]}")
        print(f"Nota: {aluno[3]:.2f}")
    if not encontrou:
        print("Aluno não encontrado.")


def atualizar_aluno(cursor, conexao):
    print("\n--- ATUALIZAR ALUNO ---")
    id_aluno = ler_inteiro("Digite o ID do aluno que deseja atualizar: ")
    cursor.execute(
        "SELECT id, nome, idade, nota FROM alunos WHERE id = ?",
        (id_aluno,)
    )
    aluno = cursor.fetchone()
    if aluno is None:
        print("Aluno não encontrado.")
        return
    print(f"Aluno atual: {aluno[1]} | Idade: {aluno[2]} | Nota: {aluno[3]:.2f}")
    print("Digite os novos dados.")
    nome = ler_texto("Novo nome: ")
    idade = ler_inteiro("Nova idade: ")
    nota = ler_nota("Nova nota (0 a 10): ")
    cursor.execute(
        """UPDATE alunos SET nome = ?, idade = ?, nota = ?
           WHERE id = ?""",
        (nome, idade, nota, id_aluno)
    )
    conexao.commit()
    print("Dados do aluno atualizados com sucesso!")


def remover_aluno(cursor, conexao):
    print("\n--- REMOVER ALUNO ---")
    id_aluno = ler_inteiro("Digite o ID do aluno que deseja remover: ")
    cursor.execute("SELECT nome FROM alunos WHERE id = ?", (id_aluno,))
    aluno = cursor.fetchone()
    if aluno is None:
        print("Aluno não encontrado.")
        return
    confirmacao = input(
        f"Tem certeza que deseja remover {aluno[0]}? (s/n): "
    ).strip().lower()
    if confirmacao == "s":
        cursor.execute("DELETE FROM alunos WHERE id = ?", (id_aluno,))
        conexao.commit()
        print("Aluno removido com sucesso!")
    else:
        print("Remoção cancelada.")


def calcular_media(cursor):
    print("\n--- MÉDIA GERAL ---")
    cursor.execute("SELECT AVG(nota) FROM alunos")
    resultado = cursor.fetchone()[0]
    if resultado is None:
        print("Nenhum aluno cadastrado. Não é possível calcular a média.")
    else:
        print(f"Média geral das notas: {resultado:.2f}")


def menu_principal():
    conexao, cursor = conectar_banco()
    print("Banco de dados conectado com sucesso!")
    try:
        while True:
            print("\n===== SISTEMA DE CADASTRO DE ALUNOS =====")
            print("1 - Cadastrar aluno")
            print("2 - Listar todos os alunos")
            print("3 - Buscar aluno pelo nome")
            print("4 - Atualizar dados de um aluno")
            print("5 - Remover aluno")
            print("6 - Mostrar média geral das notas")
            print("7 - Sair")
            opcao = input("Digite uma opção: ").strip()
            if opcao == "1":
                adicionar_aluno(cursor, conexao)
            elif opcao == "2":
                listar_alunos(cursor)
            elif opcao == "3":
                buscar_aluno(cursor)
            elif opcao == "4":
                atualizar_aluno(cursor, conexao)
            elif opcao == "5":
                remover_aluno(cursor, conexao)
            elif opcao == "6":
                calcular_media(cursor)
            elif opcao == "7":
                print("Saindo do sistema...")
                break
            else:
                print("Opção inválida! Digite uma opção de 1 a 7.")
    finally:
        conexao.close()
        print("Conexão com o banco de dados encerrada.")


if __name__ == "__main__":
    menu_principal()

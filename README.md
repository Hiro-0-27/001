# Sistema de Cadastro de Alunos

Projeto desenvolvido em Python para a atividade prática de Banco de Dados.
O sistema utiliza SQLite para armazenar os registros dos alunos.

## Integrantes do grupo

| Nome completo | Matrícula |
|---|---|
| Diogo César Oliveira Gomes da Silva | 01880286 |
| Aloísio Diogo Nascimento Lessa | 01887392 |
| José Gabriel da Silva | 01877586 |
| Arthur do Nascimento Ramos | 01940082 |

## Tecnologias utilizadas

- Python 3
- SQLite (`sqlite3`, biblioteca padrão do Python)
- SQL
- Visual Studio Code

## Funcionalidades

1. Cadastrar aluno.
2. Listar todos os alunos.
3. Buscar aluno pelo nome.
4. Atualizar dados de um aluno pelo ID.
5. Remover aluno pelo ID.
6. Calcular a média geral das notas com `AVG()`.
7. Encerrar o sistema.

## Validações e segurança

- Nome não pode ficar vazio.
- Idade deve ser um número inteiro maior que zero.
- Nota deve ser um número entre 0 e 10.
- Consultas utilizam parâmetros (`?`) para evitar concatenar diretamente dados digitados pelo usuário.
- O banco e a tabela são criados automaticamente quando o programa é executado pela primeira vez.

## Como executar

1. Instale o Python 3.
2. Abra esta pasta no Visual Studio Code.
3. Abra o terminal integrado.
4. Execute `python main.py`. No Windows, também pode ser usado `py main.py`.

O arquivo `escola.db` será criado automaticamente na mesma pasta de `main.py`.
Os dados permanecem salvos nesse arquivo mesmo depois que o programa é encerrado.

## Observação para o GitHub

O arquivo do banco (`escola.db`) é criado durante a execução e não precisa ser enviado ao repositório. O código-fonte e este README devem ser enviados.

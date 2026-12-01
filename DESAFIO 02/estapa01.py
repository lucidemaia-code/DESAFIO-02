#Nome: Heloisa Vieira Bezerra 
#Tema:02 
#Diciplina: Logica de Programação

# Listas principais para armazenar os dados em memória
# Cada livro: [codigo, titulo, autor, categoria, total, disponiveis]
livros = []

# Cada usuário: [codigo, nome, tipo, vinculo, emprestimos_realizados]
usuarios = []

# Cada empréstimo: [cod_usuario, cod_livro, dias, ativo]
emprestimos = []

TIPOS_USUARIO_VALIDOS = ("estudante", "professor", "funcionário", "funcionario")


def exibir_menu():
    """Exibe o menu principal com as 9 opções da Etapa 1."""
    print("\n" + "=" * 42)
    print("       BIBLIOPY | MENU PRINCIPAL")
    print("=" * 42)
    print("1 - Cadastrar livro")
    print("2 - Cadastrar usuário")
    print("3 - Listar livros")
    print("4 - Listar usuários")
    print("5 - Realizar empréstimo")
    print("6 - Realizar devolução")
    print("7 - Consultar situação de um livro")
    print("8 - Consultar resumo da biblioteca")
    print("0 - Encerrar aplicação")
    print("=" * 42)


def buscar_livro(codigo):
    """Localiza um livro pelo código e retorna sua lista de dados (ou None)."""
    for livro in livros:
        if livro[0] == codigo:
            return livro
    return None


def buscar_usuario(codigo):
    """Localiza um usuário pelo código e retorna sua lista de dados (ou None)."""
    for usuario in usuarios:
        if usuario[0] == codigo:
            return usuario
    return None


def ler_inteiro_positivo(mensagem):
    """Lê um valor do teclado e garante que seja um inteiro maior que zero."""
    entrada = input(mensagem).strip()
    if entrada.isdigit():
        valor = int(entrada)
        if valor > 0:
            return valor
    return None


def cadastrar_livro():
    """Cadastra um livro aplicando todas as regras do Requisito 02."""
    print("\n--- CADASTRAR LIVRO ---")
    codigo = input("Código do livro: ").strip()
    if codigo == "":
        print("Erro: O código do livro é obrigatório.")
        return

    if buscar_livro(codigo) is not None:
        print("Erro: Já existe um livro cadastrado com este código.")
        return

    titulo = input("Título da obra: ").strip()
    if titulo == "":
        print("Erro: O título da obra não pode ficar vazio.")
        return

    autor = input("Nome do autor: ").strip()
    if autor == "":
        print("Erro: O nome do autor deve ser informado.")
        return

    categoria = input("Categoria da obra: ").strip()
    if categoria == "":
        print("Erro: A categoria da obra deve ser informada.")
        return

    total = ler_inteiro_positivo("Quantidade total de exemplares: ")
    if total is None:
        print("Erro: A quantidade total deve ser um número inteiro maior que zero.")
        return

    disponiveis = total
    livros.append([codigo, titulo, autor, categoria, total, disponiveis])
    print(f"Livro '{titulo}' (código {codigo}) cadastrado com sucesso.")


def cadastrar_usuario():
    """Cadastra um usuário aplicando todas as regras do Requisito 03."""
    print("\n--- CADASTRAR USUÁRIO ---")
    codigo = input("Código do usuário: ").strip()
    if codigo == "":
        print("Erro: O código do usuário é obrigatório.")
        return

    if buscar_usuario(codigo) is not None:
        print("Erro: Já existe um usuário cadastrado com este código.")
        return

    nome = input("Nome completo: ").strip()
    if nome == "":
        print("Erro: O nome completo é obrigatório.")
        return

    tipo = input("Tipo de usuário (estudante, professor ou funcionário): ").strip().lower()
    if tipo not in TIPOS_USUARIO_VALIDOS:
        print("Erro: Tipo de usuário inválido. Informe estudante, professor ou funcionário.")
        return

    vinculo = input("Curso ou setor: ").strip()
    if vinculo == "":
        print("Erro: O curso ou setor deve ser informado.")
        return

    emprestimos_realizados = 0
    usuarios.append([codigo, nome, tipo, vinculo, emprestimos_realizados])
    print(f"Usuário '{nome}' (código {codigo}) cadastrado com sucesso.")


def listar_livros():
    """Exibe todos os livros cadastrados ou informa ausência de registros."""
    print("\n--- LISTAGEM DE LIVROS ---")
    if len(livros) == 0:
        print("Não há livros cadastrados no sistema.")
        return

    for livro in livros:
        print(
            f"Código: {livro[0]} | Título: {livro[1]} | Autor: {livro[2]} | "
            f"Categoria: {livro[3]} | Total: {livro[4]} | Disponíveis: {livro[5]}"
        )


def listar_usuarios():
    """Exibe todos os usuários cadastrados ou informa ausência de registros."""
    print("\n--- LISTAGEM DE USUÁRIOS ---")
    if len(usuarios) == 0:
        print("Não há usuários cadastrados no sistema.")
        return

    for usuario in usuarios:
        print(
            f"Código: {usuario[0]} | Nome: {usuario[1]} | Tipo: {usuario[2]} | "
            f"Curso/Setor: {usuario[3]} | Empréstimos realizados: {usuario[4]}"
        )


def realizar_emprestimo():
    """Registra um empréstimo verificando usuário, livro, disponibilidade e dias."""
    print("\n--- REALIZAR EMPRÉSTIMO ---")
    cod_usuario = input("Código do usuário: ").strip()
    usuario = buscar_usuario(cod_usuario)
    if usuario is None:
        print("Erro: Código de usuário inexistente.")
        return

    cod_livro = input("Código do livro: ").strip()
    livro = buscar_livro(cod_livro)
    if livro is None:
        print("Erro: Código de livro inexistente.")
        return

    if livro[5] <= 0:
        print("Erro: O livro não possui exemplares disponíveis no momento.")
        return

    dias = ler_inteiro_positivo("Quantidade de dias de empréstimo: ")
    if dias is None:
        print("Erro: A quantidade de dias deve ser um número inteiro positivo.")
        return

    livro[5] -= 1
    usuario[4] += 1
    emprestimos.append([cod_usuario, cod_livro, dias, True])
    print(f"Empréstimo registrado para '{usuario[1]}' referente ao livro '{livro[1]}' ({dias} dias).")


def realizar_devolucao():
    """Registra a devolução de um empréstimo ativo e atualiza o estoque."""
    print("\n--- REALIZAR DEVOLUÇÃO ---")
    cod_usuario = input("Código do usuário: ").strip()
    cod_livro = input("Código do livro: ").strip()

    for emp in emprestimos:
        if emp[0] == cod_usuario and emp[1] == cod_livro and emp[3] is True:
            emp[3] = False
            livro = buscar_livro(cod_livro)
            if livro is not None:
                livro[5] += 1
            print("Devolução registrada com sucesso.")
            return

    print("Erro: Não foi encontrado empréstimo ativo para este usuário e livro.")


def consultar_livro():
    """Exibe a situação detalhada de um livro pelo código."""
    print("\n--- CONSULTA DA SITUAÇÃO DE UM LIVRO ---")
    codigo = input("Informe o código do livro: ").strip()
    livro = buscar_livro(codigo)

    if livro is None:
        print("Erro: Nenhum livro encontrado com o código informado.")
        return

    emprestados = livro[4] - livro[5]
    print(f"Código: {livro[0]}")
    print(f"Título: {livro[1]}")
    print(f"Autor: {livro[2]}")
    print(f"Categoria: {livro[3]}")
    print(f"Total de exemplares: {livro[4]}")
    print(f"Exemplares disponíveis: {livro[5]}")
    print(f"Exemplares emprestados: {emprestados}")


def resumo_biblioteca():
    """Exibe os indicadores gerais da biblioteca com base nos dados em memória."""
    print("\n--- RESUMO GERAL DA BIBLIOTECA ---")
    total_livros = len(livros)
    total_usuarios = len(usuarios)

    emprestimos_ativos = 0
    for emp in emprestimos:
        if emp[3] is True:
            emprestimos_ativos += 1

    total_disponiveis = 0
    total_emprestados = 0
    for livro in livros:
        total_disponiveis += livro[5]
        total_emprestados += (livro[4] - livro[5])

    print(f"Quantidade total de livros cadastrados: {total_livros}")
    print(f"Quantidade total de usuários cadastrados: {total_usuarios}")
    print(f"Quantidade total de empréstimos ativos: {emprestimos_ativos}")
    print(f"Quantidade total de exemplares disponíveis: {total_disponiveis}")
    print(f"Quantidade total de exemplares emprestados: {total_emprestados}")


def main():
    """Loop principal da aplicação com seleção múltipla via match case."""
    while True:
        exibir_menu()
        opcao = input("Informe a opção desejada: ").strip()

        match opcao:
            case "1":
                cadastrar_livro()
            case "2":
                cadastrar_usuario()
            case "3":
                listar_livros()
            case "4":
                listar_usuarios()
            case "5":
                realizar_emprestimo()
            case "6":
                realizar_devolucao()
            case "7":
                consultar_livro()
            case "8":
                resumo_biblioteca()
            case "0":
                print("Encerrando o BiblioPy. Até logo!")
                break
            case _:
                print("Opção inválida! Por favor, informe uma opção válida do menu.")


if __name__ == "__main__":
    main()

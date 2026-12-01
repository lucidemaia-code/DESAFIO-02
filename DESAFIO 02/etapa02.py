#Nome:Heloisa Vieira Bezerra
#Tema:02
#Diciplina:Logica de programação

# Estruturas principais em listas:
# livros: cada item é [codigo, titulo, autor, categoria, total, disponiveis]
livros = []

# usuarios: cada item é [codigo, nome, tipo, vinculo, emprestimos_realizados]
usuarios = []

# emprestimos: cada item é [cod_usuario, cod_livro, dias, ativo]
emprestimos = []

TIPOS_USUARIO_VALIDOS = ("estudante", "professor", "funcionário", "funcionario")


def exibir_menu():
    """Exibe o menu principal com todas as 19 opções (0 a 18)."""
    print("\n" + "=" * 46)
    print("        BIBLIOPY | MENU PRINCIPAL")
    print("=" * 46)
    print("1  - Cadastrar livro")
    print("2  - Cadastrar usuário")
    print("3  - Listar livros")
    print("4  - Listar usuários")
    print("5  - Realizar empréstimo")
    print("6  - Realizar devolução")
    print("7  - Consultar situação de um livro")
    print("8  - Consultar resumo da biblioteca")
    print("9  - Alterar cadastro de livro")
    print("10 - Alterar cadastro de usuário")
    print("11 - Excluir livro")
    print("12 - Excluir usuário")
    print("13 - Visualizar matriz de movimentação")
    print("14 - Consultar análise estatística")
    print("15 - Consultar ranking de livros")
    print("16 - Realizar busca recursiva")
    print("17 - Consultar soma recursiva de empréstimos")
    print("18 - Gerar relatório consolidado")
    print("0  - Encerrar aplicação")
    print("=" * 46)


def buscar_livro(codigo):
    """Localiza um livro pelo código na lista livros."""
    for livro in livros:
        if livro[0] == codigo:
            return livro
    return None


def buscar_usuario(codigo):
    """Localiza um usuário pelo código na lista usuarios."""
    for usuario in usuarios:
        if usuario[0] == codigo:
            return usuario
    return None


def ler_inteiro_positivo(mensagem):
    """Lê um inteiro maior que zero ou retorna None se inválido."""
    texto = input(mensagem).strip()
    if texto.isdigit():
        valor = int(texto)
        if valor > 0:
            return valor
    return None


def buscar_livro_recursivo(lista_livros, codigo_procurado, indice=0):
    """
    Requisito 13: Busca recursiva de livro pelo código.
    - Casos-base: fim da lista (retorna None) ou livro encontrado (retorna o livro).
    - Chamada recursiva: avança para indice + 1 (sem for ou while).
    """
    if indice >= len(lista_livros):
        return None
    if lista_livros[indice][0] == codigo_procurado:
        return lista_livros[indice]
    return buscar_livro_recursivo(lista_livros, codigo_procurado, indice + 1)


def somar_emprestimos_recursivo(lista_valores, indice=0):
    """
    Requisito 14: Soma recursivamente os valores de uma lista numérica.
    - Caso-base: indice >= len(lista_valores) -> retorna 0.
    - Chamada recursiva: lista_valores[indice] + chamada para indice + 1.
    """
    if indice >= len(lista_valores):
        return 0
    return lista_valores[indice] + somar_emprestimos_recursivo(lista_valores, indice + 1)


# ------------------------------------------------------------------------------
# REQUISITOS 02 A 08 (ETAPA 1)
# ------------------------------------------------------------------------------

def cadastrar_livro():
    """Requisito 02: Cadastra um livro com validações."""
    print("\n--- CADASTRAR LIVRO ---")
    codigo = input("Código do livro: ").strip()
    if codigo == "":
        print("Erro: O código não pode estar vazio.")
        return
    if buscar_livro(codigo) is not None:
        print("Erro: Já existe um livro com este código.")
        return

    titulo = input("Título da obra: ").strip()
    if titulo == "":
        print("Erro: O título não pode estar vazio.")
        return

    autor = input("Nome do autor: ").strip()
    if autor == "":
        print("Erro: O nome do autor é obrigatório.")
        return

    categoria = input("Categoria da obra: ").strip()
    if categoria == "":
        print("Erro: A categoria deve ser informada.")
        return

    total = ler_inteiro_positivo("Quantidade total de exemplares: ")
    if total is None:
        print("Erro: A quantidade total deve ser um inteiro maior que zero.")
        return

    livros.append([codigo, titulo, autor, categoria, total, total])
    print(f"Livro '{titulo}' cadastrado com sucesso.")


def cadastrar_usuario():
    """Requisito 03: Cadastra um usuário com validações."""
    print("\n--- CADASTRAR USUÁRIO ---")
    codigo = input("Código do usuário: ").strip()
    if codigo == "":
        print("Erro: O código não pode estar vazio.")
        return
    if buscar_usuario(codigo) is not None:
        print("Erro: Já existe um usuário com este código.")
        return

    nome = input("Nome completo: ").strip()
    if nome == "":
        print("Erro: O nome completo é obrigatório.")
        return

    tipo = input("Tipo (estudante, professor ou funcionário): ").strip().lower()
    if tipo not in TIPOS_USUARIO_VALIDOS:
        print("Erro: Tipo de usuário inválido.")
        return

    vinculo = input("Curso ou setor: ").strip()
    if vinculo == "":
        print("Erro: O curso ou setor é obrigatório.")
        return

    usuarios.append([codigo, nome, tipo, vinculo, 0])
    print(f"Usuário '{nome}' cadastrado com sucesso.")


def listar_livros():
    """Requisito 04: Lista todos os livros cadastrados."""
    print("\n--- LISTAGEM DE LIVROS ---")
    if len(livros) == 0:
        print("Não há livros cadastrados.")
        return

    for l in livros:
        print(
            f"Código: {l[0]} | Título: {l[1]} | Autor: {l[2]} | "
            f"Categoria: {l[3]} | Total: {l[4]} | Disponíveis: {l[5]}"
        )


def listar_usuarios():
    """Requisito 04: Lista todos os usuários cadastrados."""
    print("\n--- LISTAGEM DE USUÁRIOS ---")
    if len(usuarios) == 0:
        print("Não há usuários cadastrados.")
        return

    for u in usuarios:
        print(
            f"Código: {u[0]} | Nome: {u[1]} | Tipo: {u[2]} | "
            f"Curso/Setor: {u[3]} | Empréstimos realizados: {u[4]}"
        )


def realizar_emprestimo():
    """Requisito 05: Realiza empréstimo e atualiza disponibilidade e histórico."""
    print("\n--- REALIZAR EMPRÉSTIMO ---")
    cod_u = input("Código do usuário: ").strip()
    usuario = buscar_usuario(cod_u)
    if usuario is None:
        print("Erro: Usuário não encontrado.")
        return

    cod_l = input("Código do livro: ").strip()
    livro = buscar_livro(cod_l)
    if livro is None:
        print("Erro: Livro não encontrado.")
        return

    if livro[5] <= 0:
        print("Erro: Não há exemplares disponíveis para empréstimo.")
        return

    dias = ler_inteiro_positivo("Quantidade de dias de empréstimo: ")
    if dias is None:
        print("Erro: A quantidade de dias deve ser um inteiro positivo.")
        return

    livro[5] -= 1
    usuario[4] += 1
    emprestimos.append([cod_u, cod_l, dias, True])
    print("Empréstimo registrado com sucesso.")


def realizar_devolucao():
    """Requisito 06: Registra devolução de empréstimo ativo."""
    print("\n--- REALIZAR DEVOLUÇÃO ---")
    cod_u = input("Código do usuário: ").strip()
    cod_l = input("Código do livro: ").strip()

    for emp in emprestimos:
        if emp[0] == cod_u and emp[1] == cod_l and emp[3] is True:
            emp[3] = False
            livro = buscar_livro(cod_l)
            if livro is not None:
                livro[5] += 1
            print("Devolução registrada com sucesso.")
            return

    print("Erro: Não existe empréstimo ativo correspondente.")


def consultar_livro():
    """Requisito 07: Consulta situação completa de um livro."""
    print("\n--- CONSULTA DA SITUAÇÃO DO LIVRO ---")
    codigo = input("Informe o código do livro: ").strip()
    livro = buscar_livro(codigo)
    if livro is None:
        print("Erro: Código de livro não encontrado.")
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
    """Requisito 08: Exibe o resumo geral dos indicadores em memória."""
    print("\n--- RESUMO GERAL DA BIBLIOTECA ---")
    ativos = 0
    for emp in emprestimos:
        if emp[3] is True:
            ativos += 1

    disponiveis = 0
    emprestados = 0
    for livro in livros:
        disponiveis += livro[5]
        emprestados += (livro[4] - livro[5])

    print(f"Quantidade total de livros cadastrados: {len(livros)}")
    print(f"Quantidade total de usuários cadastrados: {len(usuarios)}")
    print(f"Quantidade total de empréstimos ativos: {ativos}")
    print(f"Quantidade total de exemplares disponíveis: {disponiveis}")
    print(f"Quantidade total de exemplares emprestados: {emprestados}")


# ------------------------------------------------------------------------------
# REQUISITOS 09 A 15 (ETAPA 2)
# ------------------------------------------------------------------------------

def alterar_livro():
    """Requisito 09: Altera dados do livro (código permanece imutável)."""
    print("\n--- ALTERAR CADASTRO DE LIVRO ---")
    codigo = input("Código do livro: ").strip()
    livro = buscar_livro(codigo)
    if livro is None:
        print("Erro: Livro não encontrado.")
        return

    print(f"Código {livro[0]} (não pode ser alterado). Deixe em branco para manter.")
    novo_titulo = input(f"Novo título [{livro[1]}]: ").strip()
    novo_autor = input(f"Novo autor [{livro[2]}]: ").strip()
    nova_cat = input(f"Nova categoria [{livro[3]}]: ").strip()
    nova_qtd_txt = input(f"Nova quantidade total [{livro[4]}]: ").strip()

    if novo_titulo != "":
        livro[1] = novo_titulo
    if novo_autor != "":
        livro[2] = novo_autor
    if nova_cat != "":
        livro[3] = nova_cat
    if nova_qtd_txt != "":
        if nova_qtd_txt.isdigit() and int(nova_qtd_txt) > 0:
            nova_qtd = int(nova_qtd_txt)
            ja_emprestados = livro[4] - livro[5]
            if nova_qtd >= ja_emprestados:
                livro[4] = nova_qtd
                livro[5] = nova_qtd - ja_emprestados
            else:
                print("Aviso: Quantidade menor que exemplares já emprestados. Estoque mantido.")
        else:
            print("Aviso: Quantidade inválida. Estoque mantido.")

    print("Cadastro do livro atualizado.")


def alterar_usuario():
    """Requisito 09: Altera dados do usuário (código permanece imutável)."""
    print("\n--- ALTERAR CADASTRO DE USUÁRIO ---")
    codigo = input("Código do usuário: ").strip()
    usuario = buscar_usuario(codigo)
    if usuario is None:
        print("Erro: Usuário não encontrado.")
        return

    print(f"Código {usuario[0]} (não pode ser alterado). Deixe em branco para manter.")
    novo_nome = input(f"Novo nome [{usuario[1]}]: ").strip()
    novo_tipo = input(f"Novo tipo [{usuario[2]}]: ").strip().lower()
    novo_vinculo = input(f"Novo curso/setor [{usuario[3]}]: ").strip()

    if novo_nome != "":
        usuario[1] = novo_nome
    if novo_tipo != "":
        if novo_tipo in TIPOS_USUARIO_VALIDOS:
            usuario[2] = novo_tipo
        else:
            print("Aviso: Tipo inválido. Tipo anterior mantido.")
    if novo_vinculo != "":
        usuario[3] = novo_vinculo

    print("Cadastro do usuário atualizado.")


def excluir_livro():
    """Requisito 09: Exclui livro sem empréstimo ativo mediante confirmação."""
    print("\n--- EXCLUIR LIVRO ---")
    codigo = input("Código do livro a excluir: ").strip()
    livro = buscar_livro(codigo)
    if livro is None:
        print("Erro: Livro não encontrado.")
        return

    for emp in emprestimos:
        if emp[1] == codigo and emp[3] is True:
            print("Erro: O livro possui empréstimo ativo e não pode ser excluído.")
            return

    confirmacao = input(f"Confirma a exclusão do livro '{livro[1]}' (S/N)? ").strip().upper()
    if confirmacao == "S":
        livros.remove(livro)
        print("Livro excluído com sucesso.")
    else:
        print("Exclusão cancelada.")


def excluir_usuario():
    """Requisito 09: Exclui usuário sem empréstimo ativo mediante confirmação."""
    print("\n--- EXCLUIR USUÁRIO ---")
    codigo = input("Código do usuário a excluir: ").strip()
    usuario = buscar_usuario(codigo)
    if usuario is None:
        print("Erro: Usuário não encontrado.")
        return

    for emp in emprestimos:
        if emp[0] == codigo and emp[3] is True:
            print("Erro: O usuário possui empréstimos ativos e não pode ser excluído.")
            return

    confirmacao = input(f"Confirma a exclusão do usuário '{usuario[1]}' (S/N)? ").strip().upper()
    if confirmacao == "S":
        usuarios.remove(usuario)
        print("Usuário excluído com sucesso.")
    else:
        print("Exclusão cancelada.")


def montar_matriz_movimentacao():
    """
    Requisito 10: Constrói a matriz de movimentação (linhas = usuários, colunas = livros)
    e as listas auxiliares correspondentes de códigos de usuários e livros.
    """
    aux_usuarios = [u[0] for u in usuarios]
    aux_livros = [l[0] for l in livros]

    matriz = []
    for _ in range(len(aux_usuarios)):
        linha = [0] * len(aux_livros)
        matriz.append(linha)

    for emp in emprestimos:
        cod_u = emp[0]
        cod_l = emp[1]
        if cod_u in aux_usuarios and cod_l in aux_livros:
            i = aux_usuarios.index(cod_u)
            j = aux_livros.index(cod_l)
            matriz[i][j] += 1

    return matriz, aux_usuarios, aux_livros


def visualizar_matriz_movimentacao():
    """Requisito 10: Percorre e exibe a matriz com totais por linha e por coluna."""
    print("\n--- MATRIZ DE MOVIMENTAÇÃO (USUÁRIOS x LIVROS) ---")
    if len(usuarios) == 0 or len(livros) == 0:
        print("É necessário ter ao menos um usuário e um livro cadastrados.")
        return

    matriz, aux_usuarios, aux_livros = montar_matriz_movimentacao()

    cabecalho = "Usr \\ Liv | " + " | ".join(f"{cod:>5}" for cod in aux_livros) + " | Total"
    print(cabecalho)
    print("-" * len(cabecalho))

    totais_colunas = [0] * len(aux_livros)
    for i in range(len(aux_usuarios)):
        soma_linha = 0
        celulas = ""
        for j in range(len(aux_livros)):
            valor = matriz[i][j]
            soma_linha += valor
            totais_colunas[j] += valor
            celulas += f"{valor:>5} | "
        print(f"{aux_usuarios[i]:<9} | {celulas}{soma_linha:>5}")

    print("-" * len(cabecalho))
    print("Total Col | " + " | ".join(f"{tot:>5}" for tot in totais_colunas) + " |")


def analise_estatistica():
    """Requisito 11: Calcula estatísticas gerais e trata ausência de dados/empates."""
    print("\n--- ANÁLISE ESTATÍSTICA DE USO DA BIBLIOTECA ---")
    if len(livros) == 0:
        print("Não há livros cadastrados para gerar análise estatística.")
        return

    qtds_por_usuario = [u[4] for u in usuarios]
    total_emprestimos = somar_emprestimos_recursivo(qtds_por_usuario)

    media_usuario = total_emprestimos / len(usuarios) if len(usuarios) > 0 else 0.0
    media_livro = total_emprestimos / len(livros) if len(livros) > 0 else 0.0

    # Contagem de empréstimos por livro mantendo a ordem da lista livros
    contagens = []
    for l in livros:
        qtd_l = 0
        for emp in emprestimos:
            if emp[1] == l[0]:
                qtd_l += 1
        contagens.append([l[0], l[1], qtd_l])

    mais_emprestado_txt = "Nenhum empréstimo registrado"
    menos_emprestado_txt = "Nenhum livro com empréstimo registrado"
    usuario_mais_txt = "Nenhum empréstimo registrado"

    if total_emprestimos > 0:
        maior_qtd = max(item[2] for item in contagens)
        empatados_maior = sorted([item[1] for item in contagens if item[2] == maior_qtd], key=str.lower)
        mais_emprestado_txt = f"{', '.join(empatados_maior)} ({maior_qtd} empréstimo(s))"

        positivos = [item for item in contagens if item[2] > 0]
        if len(positivos) > 0:
            menor_qtd = min(item[2] for item in positivos)
            empatados_menor = sorted([item[1] for item in positivos if item[2] == menor_qtd], key=str.lower)
            menos_emprestado_txt = f"{', '.join(empatados_menor)} ({menor_qtd} empréstimo(s))"

        if len(usuarios) > 0:
            maior_u = max(u[4] for u in usuarios)
            if maior_u > 0:
                empatados_u = sorted([u[1] for u in usuarios if u[4] == maior_u], key=str.lower)
                usuario_mais_txt = f"{', '.join(empatados_u)} ({maior_u} empréstimo(s))"

    total_exemplares = sum(l[4] for l in livros)
    disp_exemplares = sum(l[5] for l in livros)
    emp_exemplares = total_exemplares - disp_exemplares

    perc_disponiveis = (disp_exemplares / total_exemplares * 100) if total_exemplares > 0 else 0.0
    perc_emprestados = (emp_exemplares / total_exemplares * 100) if total_exemplares > 0 else 0.0

    print(f"Total de empréstimos realizados: {total_emprestimos}")
    print(f"Média de empréstimos por usuário: {media_usuario:.2f}")
    print(f"Média de empréstimos por livro: {media_livro:.2f}")
    print(f"Livro mais emprestado: {mais_emprestado_txt}")
    print(f"Livro menos emprestado (com >= 1 empréstimo): {menos_emprestado_txt}")
    print(f"Usuário que mais realizou empréstimos: {usuario_mais_txt}")
    print(f"Percentual de livros atualmente disponíveis: {perc_disponiveis:.2f}%")
    print(f"Percentual de livros atualmente emprestados: {perc_emprestados:.2f}%")


def ranking_livros():
    """
    Requisito 12: Gera ranking decrescente de empréstimos com desempate
    alfabético pelo título, sem alterar a lista original 'livros'.
    """
    print("\n--- RANKING DE LIVROS MAIS EMPRESTADOS ---")
    if len(livros) == 0:
        print("Não há livros cadastrados.")
        return

    ranking = []
    for l in livros:
        qtd = 0
        for emp in emprestimos:
            if emp[1] == l[0]:
                qtd += 1
        # [codigo, titulo, autor, qtd]
        ranking.append([l[0], l[1], l[2], qtd])

    n = len(ranking)
    for i in range(n):
        for j in range(0, n - i - 1):
            atual = ranking[j]
            proximo = ranking[j + 1]
            deve_trocar = False

            if atual[3] < proximo[3]:
                deve_trocar = True
            elif atual[3] == proximo[3] and atual[1].lower() > proximo[1].lower():
                deve_trocar = True

            if deve_trocar:
                ranking[j], ranking[j + 1] = ranking[j + 1], ranking[j]

    for pos, item in enumerate(ranking, start=1):
        print(
            f"{pos}ª posição | Código: {item[0]} | Título: {item[1]} | "
            f"Autor: {item[2]} | Empréstimos realizados: {item[3]}"
        )


def executar_busca_recursiva():
    """Requisito 13: Consulta livro usando buscar_livro_recursivo()."""
    print("\n--- BUSCA RECURSIVA DE LIVRO ---")
    codigo = input("Informe o código do livro: ").strip()
    encontrado = buscar_livro_recursivo(livros, codigo, 0)
    if encontrado is not None:
        print(
            f"Encontrado -> Código: {encontrado[0]} | Título: {encontrado[1]} | "
            f"Autor: {encontrado[2]} | Categoria: {encontrado[3]} | "
            f"Disponíveis: {encontrado[5]}/{encontrado[4]}"
        )
    else:
        print("None (Livro não encontrado na lista).")


def executar_soma_recursiva():
    """Requisito 14: Calcula e exibe a soma recursiva de empréstimos."""
    print("\n--- SOMA RECURSIVA DE EMPRÉSTIMOS ---")
    valores = [u[4] for u in usuarios]
    total = somar_emprestimos_recursivo(valores, 0)
    print(f"Quantidades por usuário: {valores}")
    print(f"Total de empréstimos (soma recursiva): {total}")


def relatorio_consolidado():
    """Requisito 15: Gera o relatório consolidado final."""
    print("\n" + "=" * 46)
    print("       RELATÓRIO CONSOLIDADO FINAL")
    print("=" * 46)

    total_livros = len(livros)
    total_usuarios = len(usuarios)
    total_emp = len(emprestimos)
    ativos = sum(1 for emp in emprestimos if emp[3] is True)
    devolvidos = total_emp - ativos

    livro_mais_txt = "Nenhum"
    usuario_mais_txt = "Nenhum"

    if total_emp > 0 and len(livros) > 0:
        contagens = []
        for l in livros:
            q = sum(1 for emp in emprestimos if emp[1] == l[0])
            contagens.append([l[1], q])
        maior_q = max(item[1] for item in contagens)
        if maior_q > 0:
            top_l = sorted([item[0] for item in contagens if item[1] == maior_q], key=str.lower)[0]
            livro_mais_txt = f"{top_l} ({maior_q})"

    if total_emp > 0 and len(usuarios) > 0:
        maior_u = max(u[4] for u in usuarios)
        if maior_u > 0:
            top_u = sorted([u[1] for u in usuarios if u[4] == maior_u], key=str.lower)[0]
            usuario_mais_txt = f"{top_u} ({maior_u})"

    # Categorias em lista de pares [categoria, quantidade]
    por_categoria = []
    for l in livros:
        cat = l[3]
        achou = False
        for item in por_categoria:
            if item[0].lower() == cat.lower():
                item[1] += 1
                achou = True
                break
        if not achou:
            por_categoria.append([cat, 1])

    categoria_maior_txt = "Nenhuma"
    if len(por_categoria) > 0:
        maior_cat_qtd = max(item[1] for item in por_categoria)
        top_cats = sorted([item[0] for item in por_categoria if item[1] == maior_cat_qtd], key=str.lower)
        categoria_maior_txt = f"{top_cats[0]} ({maior_cat_qtd})"

    total_ex = sum(l[4] for l in livros)
    emp_ex = sum(l[4] - l[5] for l in livros)
    perc_utilizacao = (emp_ex / total_ex * 100) if total_ex > 0 else 0.0

    print(f"Total de livros cadastrados: {total_livros}")
    print(f"Total de usuários cadastrados: {total_usuarios}")
    print(f"Total de empréstimos realizados: {total_emp}")
    print(f"Total de empréstimos ativos: {ativos}")
    print(f"Total de devoluções realizadas: {devolvidos}")
    print(f"Livro mais emprestado: {livro_mais_txt}")
    print(f"Usuário que mais utilizou a biblioteca: {usuario_mais_txt}")
    print(f"Categoria com maior quantidade de livros: {categoria_maior_txt}")
    print("Quantidade de livros por categoria:")
    if len(por_categoria) > 0:
        for cat, qtd in por_categoria:
            print(f"  - {cat}: {qtd}")
    else:
        print("  - Nenhuma categoria cadastrada")
    print(f"Percentual de utilização do acervo: {perc_utilizacao:.2f}%")
    print("=" * 46)


def main():
    """Loop principal com match case para as opções 0 a 18."""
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
            case "9":
                alterar_livro()
            case "10":
                alterar_usuario()
            case "11":
                excluir_livro()
            case "12":
                excluir_usuario()
            case "13":
                visualizar_matriz_movimentacao()
            case "14":
                analise_estatistica()
            case "15":
                ranking_livros()
            case "16":
                executar_busca_recursiva()
            case "17":
                executar_soma_recursiva()
            case "18":
                relatorio_consolidado()
            case "0":
                print("Encerrando o BiblioPy. Até logo!")
                break
            case _:
                print("Opção inválida! Por favor, escolha uma opção válida.")


if __name__ == "__main__":
    main()

def remover_filme(filmes_assistidos):
    filme_remover = input("Digite o nome do filme que deseja remover: ").lower()
    for filme in filmes_assistidos:
        if filme. lower() == filme_remover.lower():
            filmes_assistidos.remove(filme)
            print("Filme " , filme , " removido com sucesso!")
            return filmes_assistidos
    print("Filme não encontrado!")
    return filmes_assistidos

def avaliar_filme( filmes_assistidos):
    filme_avaliar = input('Digite o nome do filme que deseja avaliar: ').lower().strip()
    for filme in filmes_assistidos:
        if filme[0].lower() ==  filme_avaliar:
            nota = input('Digite sua nota para "' + filme[0] + '": ')
            filme[1] = nota
            print('Nota salva com sucesso!')
            return filmes_assistidos
    print('Filme não encontrado!')
    return filmes_assistidos

def adicionar_comentario(filmes_assistidos):
    filme_comentar = input("Digite o nome do filme que deseja comentar: ")
    for filme in filmes_assistidos:
        if filme.lower() == filme_comentar.lower():
            comentario = input("Digite o comentário do filme: ")
            print("Comentário adicionado com sucesso")
            return filmes_assistidos
    print("Filme não encontrado!")
    return filmes_assistidos

def editar_filme(filmes_assistidos):
    filme_editar = input("Digite o nome do filme que deseja editar: ")
    for i in range(len(filmes_assistidos)):
        if filmes_assistidos[i].lower() == filme_editar.lower():
            novo_nome = input("Digite o novo nome do filme: ")
            filmes_assistidos[i] = novo_nome
            print("Filme " , filme_editar , " editado com sucesso! Novo nome: " , novo_nome)
            return filmes_assistidos
    print("Filme não encontrado!")
    return filmes_assistidos

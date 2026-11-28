def adicionar_filme(filmes,filme):
    filmes.append(filme)

def listar_filmes(filmes):
    for filme in filmes:
        print(filme)

def avaliar_filme(filmes, filme, nota):
    if filme in filmes:
        filmes[filme] = nota
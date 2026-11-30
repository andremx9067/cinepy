def buscar_filme(filmes_assistidos, nome):
    for filme in filmes_assistidos:
        if filme[0] == nome:
            return filme


def editar_filme(indice, dado, nome):
    filme = buscar_filme(nome)
    filme[indice] = dado

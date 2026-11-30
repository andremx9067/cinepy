def editar_filme(filmes_assistidos, nome, indice, dado):
    for filme in filmes_assistidos:
        if filme[0].lower() == nome.lower():
            filme[indice] = dado

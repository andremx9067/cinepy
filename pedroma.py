def editar_filme(filmes_assistidos, indice, dado, nome):
    f = False
    for filme in filmes_assistidos:
        if filme[0] == nome:
            filme[indice] = dado
            print('dados alterados!')
            f = True
    if f == False:
        print('Algo deu errado!')




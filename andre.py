def adicionar_filme(filmes_assistidos,nome):
    filme = [str(nome), "", "", "", ""]
    filmes_assistidos.append(filme)

def listar_filmes(filmes_assistidos):
    for item in range(len(filmes_assistidos)):
        print(item+1,':', filmes_assistidos[item])

def buscar_filme(filmes_assistidos,nome):
    
    for filme in range(len(filmes_assistidos)):
        if filme.lower() == nome.lower():
            return True
    return False

def adicionar_filme(filmes_assistidos,nome):
    filme = [str(nome), "", "", "", ""]
    filmes_assistidos.append(filme)

def listar_filmes(filmes_assistidos):
    for item in range(len(filmes_assistidos)):
        print(item+1,':', filmes_assistidos[item])

def buscar_filme(filme):
    
    for item in range(len(filmes_assistidos)):
        if filmes_assistidos[item].lower() == filme:
            print('filme encontrado: ',filmes_assistidos[item])
            return True
    
    return False

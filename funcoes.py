def adicionar_filme(filmes_assistidos,filme):
    filmes_assistidos.append(filme)

def listar_filmes(filmes_assistidos):
    for i in range(len(filmes_assistidos)):
        print(i+1,':', filmes_assistidos[i])

def buscar_filme(filmes_assistidos):

    buscar = input('Digite aqui o nome do filme que procura: ').lower()
    encontrado = False

    for item in range(len(filmes_assistidos)):
        if filmes_assistidos[item].lower() == buscar:
            print('filme encontrado: ',filmes_assistidos[item])
            encontrado = True
    
    if encontrado == False:
        print('filme não encontrado!')


            
        
            
    

        

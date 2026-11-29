def adicionar_filme(filmes_assistidos,filme):
    filmes_assistidos.append(filme)

def listar_filmes(filmes_assistidos):
    for item in range(len(filmes_assistidos)):
        print(item+1,':', filmes_assistidos[item])

def buscar_filme(filmes_assistidos):

    buscar = input('Digite aqui o nome do filme que procura: ').lower()
    encontrado = False

    for item in range(len(filmes_assistidos)):
        if filmes_assistidos[item].lower() == buscar:
            print('filme encontrado: ',filmes_assistidos[item])
            encontrado = True
    
    if encontrado == False:
        print('filme não encontrado!')

def editar_filme(filmes_assistidos):
    filme_editar = input("Digite o nome do filme que deseja editar: ")
    encontrado = False
    for i in range(len(filmes_assistidos)):
        if filmes_assistidos[i].lower() == filme_editar.lower():
            novo_nome = input("Digite o novo nome do filme: ")
            filmes_assistidos[i] = novo_nome
            print("Filme " , filme_editar , " editado com sucesso! Novo nome: " , novo_nome)
            encontrado = True
            break
    if encontrado == False:
        print("Filme não encontrado!")

def remover_filme(filmes_assistidos):
    filme_remover = input("Digite o nome do filme que deseja remover: ").lower()
    encontrado = False
    for filme in filmes_assistidos:
        if filme. lower() == filme_remover:
            filmes_assistidos.remove(filme)
            print("Filme " , filme , " removido com sucesso!")
            encontrado = True
            break
    if encontrado == False:
        print("Filme não encontrado!")

def avaliar_filme(filmes_assistidos):
    filme_avaliar = input("Digite o nome do filme que deseja avaliar: ")
    encontrado = False
    for filme in filmes_assistidos:
        if filme.lower() == filme_avaliar.lower():
            nota = input("Digite a nota do filme (0 a 10): ")
            nota = float(nota)
            if nota < 0 or nota > 10:
                print("Nota inválida! A nota deve estar entre 0 e 10.")
            else:
                print("Filme " , filme , "Avaliado com sucesso! Nota:" , nota)
                encontrado = True
                break
    if encontrado == False:
        print("Filme não encontrado!")

def adicionar_comentario(filmes_assistidos):
    filme_comentar = input("Digite o nome do filme que deseja comentar: ")
    encontrado = False
    for filme in filmes_assistidos:
        if filme.lower() == filme_comentar.lower():
            comentario = input("Digite o comentário do filme: ")
            print("Comentário adicionado ao filme " , filme , ": " , comentario)
            encontrado = True
            break
    if encontrado == False:
        print("Filme não encontrado!")
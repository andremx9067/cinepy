import andre 
import pedin 
import pedroma

print('Bem vindo ao CinePy!')
print('-'*20)

favoritos = []
filmes_assistidos = []

while True:
    print('Digite um numero:\n 1: adicionar filme\n 2: listar filmes\n 3: buscar filme\n 4: editar filme\n 5: remover filme\n 6: avaliar filme\n 7: adicionar comentário\n 8: favoritar filme\n 9: Sair\n')
    op = input().strip()
    print('-'*20)
    
    if op == "1":
        nome = input('Digite aqui o nome do filme: ').lower().strip()
        if nome:
            andre.adicionar_filme(filmes_assistidos, nome)
            print('Filme adicionado!')
        else:
            print('Erro! Digite um nome de filme válido.')
            
    elif op == '2':
        andre.listar_filmes(filmes_assistidos)
    
    elif op == '3':
        buscar_nome = input('Digite aqui o nome do filme que deseja buscar: ').lower()
        if andre.buscar_filme(filmes_assistidos,buscar_nome):
            print('Filme encontrado!\n',andre.buscar_filme(filmes_assistidos,buscar_nome))
        else:
            print('Filme não encontrado!')
    
    elif op == '4':
        pedroma.editar_filme(filmes_assistidos)

    elif op == '5':
        pedin.remover_filme(filmes_assistidos=pedin.remover_filme(filmes_assistidos))
    
    elif op == '6':
        pedin.avaliar_filme(filmes_assistidos)
    
    elif op == '7':
        pedin.adicionar_comentario(filmes_assistidos)
    
    elif op == '8':
        favorito = input('Digite aqui o filme que deseja favoritar: ').strip()
        andre.adicionar_favoritos(favoritos, filmes_assistidos, favorito)
    
    elif op == '9':
        print('Saindo...volte em breve!')
        break

    else:
        print('Ops! parece que essa opção não existe.' )
    
    print('-'*20)


    

    

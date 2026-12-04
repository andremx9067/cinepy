import andre 
import pedin 
import pedroma

print('Bem vindo ao CinePy!')
print('-'*50)

favoritos = []
filmes_assistidos = []

while True:
    print(f' 1: Adicionar filme {" "*6} 2: Listar filmes\n 3: Buscar filme {" "*9} 4: Editar filme\n 5: Remover filme {" "*8} 6: Avaliar filme\n 7: Adicionar comentário {" "} 8: Favoritar filme\n 9: Listar favoritos      10: Sair\n')
    op = input().strip()
    print('-'*50)
    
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
        pedin.remover_filme(filmes_assistidos)
    
    elif op == '6':
        pedin.avaliar_filme(filmes_assistidos)
    
    elif op == '7':
        pedin.adicionar_comentario(filmes_assistidos)
    
    elif op == '8':
        favorito = input('Digite aqui o filme que deseja favoritar: ').strip()
        andre.adicionar_favoritos(favoritos, filmes_assistidos, favorito)

    elif op == '9':
       print(andre.listar_favoritos(favoritos))
    
    elif op == '10':
        print('Saindo...volte em breve!')
        break

    else:
        print('Ops! parece que essa opção não existe.' )
    
    print('-'*50)


    

    

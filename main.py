
print('Bem vindo ao CinePy!')
print('-'*20)

import andre 
import pedin 
import pedroma

favoritos = []
filmes_assistidos = []
continuar = 's'

while continuar == 's':

    print('Digite um numero:\n 1: adicionar filme\n 2: listar filmes\n 3: buscar filme\n 4: editar filme\n 5: remover filme\n 6: avaliar filme\n 7: adicionar comentário\n 8: favoritar filme\n')
    op = input().strip()
    print('-'*20)
    
    if op == "1":
        nome = input('Digite aqui o nome do filme: ')
        andre.adicionar_filme(filmes_assistidos, nome)
        print('Filme adicionado!')
    
    elif op == '2':
        andre.listar_filmes(filmes_assistidos)

    elif op == '3':
        andre.buscar_filme(filmes_assistidos)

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

    else:
        print('Ops! parece que essa opção não existe.' )

    print('-'*20)
    continuar = input('continuar? (s/n): ').lower().strip()
    

    

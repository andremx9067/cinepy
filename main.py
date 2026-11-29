print('Bem vindo ao CinePy!')
print('-'*20)

from funcoes import adicionar_filme, listar_filmes, buscar_filme , remover_filme, avaliar_filme , editar_filme , adicionar_comentario

filmes_assistidos = []
continuar = 's'

    while continuar == 's':

        print('Digite um numero:\n 1: adicionar filme\n 2: listar filmes\n 3: buscar filme\n 4: editar filme\n 5: remover filme\n 6: avaliar filme\n 7: adicionar comentário\n')
        op = input().strip()
        print('-'*20)
        if op == "1":
            nome = input('Digite aqui o nome do filme: ')
            adicionar_filme(filmes_assistidos, nome)
            print('Filme adicionado!')
        elif op == '2':
            listar_filmes(filmes_assistidos)

        elif op == '3':
            buscar_filme(filmes_assistidos)

        elif op == '4':
            editar_filme(filmes_assistidos)

        elif op == '5':
            remover_filme(filmes_assistidos)

        elif op == '6':
            avaliar_filme(filmes_assistidos)

        elif op == '7':
            adicionar_comentario(filmes_assistidos)

        else:
            print('Ops! parece que essa opção não existe.' )

        print('-'*20)
        continuar = input('continuar? (s/n): ').lower().strip()
    

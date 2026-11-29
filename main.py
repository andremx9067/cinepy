print("========= CINEPY =========")
print('Bem vindo ao CinePy!')
print('-'*20)

from funcoes import adicionar_filme, listar_filmes, buscar_filme , remover_filme, avaliar_filme , editar_filme , adicionar_comentario
filmes_assistidos = []
continuar = 's'

while continuar == 's':
    print('Digite um numero:\n 1: adicionar filme\n 2: listar filmes\n 3: buscar filme\n')
    op = input()
    if op == "1":
        
        nome = input('Digite aqui o nome do filme: ')
        adicionar_filme(filmes_assistidos, nome)
        print('Filme adicionado!')

    elif op == '2':
        listar_filmes(filmes_assistidos)

    elif op == '3':
        buscar_filme(filmes_assistidos)

    continuar = input('continuar? (s/n): ').lower()

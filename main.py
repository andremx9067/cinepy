print('Bem vindo ao CinePy!')

from funcoes import adicionar_filme, listar_filmes, buscar_filme


filmes_assistidos = []
continuar = 's'

while continuar == 's':
    op = input('Escolha uma das opcões aqui -> adicionar filme, listar filmes, buscar filme: ')
    
    if op == 'adicionar filme':
        quantidade = int(input('Digite a quantidade de filmes que deseja adicionar: '))
        for i in range(quantidade):
            nome = input('Digite aqui o nome do filme: ')
            adicionar_filme(filmes_assistidos, nome)
        print('filmes assistidos: ', filmes_assistidos)

    elif op == 'listar filmes':
        listar_filmes(filmes_assistidos)

    elif op == 'buscar filme':
        buscar_filme(filmes_assistidos)

    continuar = input('continuar? (s/n): ').lower()


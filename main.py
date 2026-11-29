from funcoes import adicionar_filme, listar_filmes, buscar_filme
oiii
filmes_assistidos = []
quantidade = int(input('Digite a quantidade de filmes que deseja adicionar: '))

for i in range(quantidade):
    nome = input('Digite aqui o nome do filme: ')
    adicionar_filme(filmes_assistidos, nome)

print('filmes cadastrados:', filmes_assistidos)
listar_filmes(filmes_assistidos)
buscar_filme(filmes_assistidos)


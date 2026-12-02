def editar_filme(filmes_assistidos):
    nome = input('Qual filme deseja editar?')
    print('Oque deseja editar?\n "0" = nome\n "1" = nota\n "2" = Streaming \n "3" = Analise')
    indice = int(input())
    print('Substituir por:')
    dado = input()
    f = False
    for filme in filmes_assistidos:
        if filme[0] == nome:
            filme[indice] = dado
            print('dado alterados!')
            f = True
    if f == False:
        print('Algo deu errado!')




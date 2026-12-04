def editar_filme(filmes_assistidos):

    nome = input('Qual filme deseja editar?').lower()
    print('Oque deseja editar?\n "0" = nome \n "1" = nota \n "2" = Data \n "3" = Streaming \n "4" = Analise')
    
    while True:
        try:
            indice = int(input())
            if  0 <= indice <= 4:
                break
            else:
                print("opção inválida! Tente novamente")
            
        except ValueError:
            print("Opção inválida! Tente novamente")
            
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




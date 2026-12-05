def editar_filme(filmes_assistidos):
    nome = input('Qual filme deseja editar?').lower()
    print('Oque deseja editar?\n "0" = nome \n "1" = nota \n "2" = Data \n "3" = Streaming \n "4" = Comentário')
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
        
def data(filmes_assistidos):
    nome = input('Filme que deseja registrar a data: ').lower()
    for filme in filmes_assistidos:
        if filme[0] == nome:
            data = input('Digite a data:')
            filme[2] = data
            print('Data salva com sucesso!')
            return filmes_assistidos
    print('Filme não encontrado!')
    return filmes_assistidos

def streaming(filmes_assistidos):
    nome = input('Filme que deseja registrar o streaming: ').lower()
    for filme in filmes_assistidos:
        if filme[0] == nome:
            plat = input('Escreva o nome do streaming:')
            filme[3] = plat
            print('streaming salvo com sucesso!')
            return filmes_assistidos
    print('Filme não encontrado!')
    return filmes_assistidos




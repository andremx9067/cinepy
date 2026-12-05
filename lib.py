import csv
arquivo = open("filmes.csv", "r", encoding="utf-8")
linhas = arquivo.readlines()
filmes_assistidos = []
for i in range(len(linhas)):
    linha = []
    texto = ""
    for j in range(len(linhas[i])):
        if linhas[i][j] != "," and linhas[i][j] !=  "\n":
            texto += linhas[i][j]
        else:
            linha.append(texto)
            texto = ""
    if texto != "":
        linha.append(texto)
    filmes_assistidos.append(linha)
arquivo.close()
filmes_assistidos = filmes_assistidos[1:]

from estilo import(
    mostrar_menu,
    mostrar_sucesso,
    mostrar_erro,
    ler_entrada,
    mostrar_aviso
)

def adicionar_filme(filmes_assistidos,nome):
    
    filme = [str(nome), "", "", "", ""]
    filmes_assistidos.append(filme)
    arquivo = open("filmes.csv", "a", encoding="utf-8")
    arquivo.write(nome + ",,,,\n")
    arquivo.close()
def listar_filmes(filmes_assistidos):
    
    for item in range(len(filmes_assistidos)):
        print(item+1,':', filmes_assistidos[item])

def buscar_filme(filmes_assistidos,buscar_nome):
    
    for filme in filmes_assistidos:
        if filme[0].lower() == buscar_nome.lower():
            return filme
    return False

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

def remover_filme(filmes_assistidos):
    filme_remover = input("Digite o nome do filme que deseja remover: ").lower().strip()
    for filme in filmes_assistidos:
        if filme[0].lower() == filme_remover:
            filmes_assistidos.remove(filme)
            mostrar_sucesso("Filme " + filme[0] + " removido com sucesso!")
            return filmes_assistidos
    return filmes_assistidos

def avaliar_filme( filmes_assistidos):
    filme_avaliar = input('Digite o nome do filme que deseja avaliar: ').lower().strip()
    for filme in filmes_assistidos:
        if filme[0].lower() ==  filme_avaliar:
            nota = input('Digite sua nota para "' + filme[0] + '": ')
            filme[1] = nota
            mostrar_sucesso('Nota ' + str(nota) + ' salva com sucesso!')
            return filmes_assistidos
    mostrar_aviso('Filme não encontrado!')
    return filmes_assistidos

def adicionar_comentario(filmes_assistidos):
    filme_comentar = input("Digite o nome do filme que deseja comentar: ")
    for filme in filmes_assistidos:
        if filme[0].lower() == filme_comentar.lower():
            comentario = input("Digite o comentário do filme: ")
            filme.append(comentario)
            mostrar_sucesso("Comentário adicionado com sucesso")
            return filmes_assistidos
    mostrar_aviso("Filme não encontrado!")
    return filmes_assistidos

def adicionar_favoritos(favoritos, filmes_assistidos, favorito):
    encontrado = False

    for filme in filmes_assistidos:
        if filme[0].strip().lower() == favorito.lower().strip():
            encontrado = True

            ja_existe = False
            for item in favoritos:
                if item.lower().strip() == favorito.lower().strip():
                    ja_existe = True
                    break

            if not ja_existe:
                mostrar_sucesso('O filme ' + favorito + ' foi adicionado a sua lista de favoritos!')
                favoritos.append(favorito)
            else:
                print('Este filme já está em sua lista de favoritos!')

            break

    if not encontrado:
        print('Ops! filme não encontrado.')

def listar_favoritos(favoritos):
    
    if not favoritos:
       return 'Não existe nenhum filme na sua lista de favoritos ainda!'
    
    resultado = ""
    for item in range(len(favoritos)):
        resultado +=f' {item+1} : {favoritos[item]}\n'
    return resultado
        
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





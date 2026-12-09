import csv
from pathlib import Path
from estilo import(
    mostrar_menu,
    mostrar_sucesso,
    mostrar_erro,
    ler_entrada,
    mostrar_aviso
)

csv_path = Path(__file__).resolve().parent / "filmes.csv"

def salvar_filmes(filmes_assistidos):
    with open(csv_path, "w", newline="", encoding="utf-8") as arquivo:
        escritor= csv.writer(arquivo)
        escritor.writerow(["Nome", "Nota","Data", "Streaming", "Comentario"])
        escritor.writerows(filmes_assistidos)

def carregar_filmes():
    try:
        with open(csv_path, "r", newline="", encoding="utf-8") as arquivo:
            leitor= csv.reader(arquivo)
            next(leitor,None)
            return list(leitor)
    except FileNotFoundError:
        with open(csv_path, "w", newline="" , encoding="utf-8") as arquivo:
            escritor= csv.writer(arquivo)
            escritor.writerow(["Nome", "Nota","Data", "Streaming", "Comentario"])
        return []

def adicionar_filme(filmes_assistidos,nome):
    filme = [str(nome), "", "", "", ""]
    filmes_assistidos.append(filme)
    salvar_filmes(filmes_assistidos)

def listar_filmes(filmes_assistidos):
    
    for item in range(len(filmes_assistidos)):
        print(item+1,':', filmes_assistidos[item])

def buscar_filme(filmes_assistidos,buscar_nome):
    
    for filme in filmes_assistidos:
        if filme[0].lower().strip() == buscar_nome.lower().strip():
            return filme
    return False

def editar_filme(filmes_assistidos):
    nome = ler_entrada('Qual filme deseja editar?').lower()
    print('Oque deseja editar?\n "0" = nome \n "1" = nota \n "2" = Data \n "3" = Streaming \n "4" = Comentário')
    while True:
        try:
            indice = int(input())
            if  0 <= indice <= 4:
                break
            else:
                mostrar_aviso("opção inválida! Tente novamente")
        except ValueError:
            mostrar_aviso("Opção inválida! Tente novamente") 
    print('Substituir por:')
    dado = input()
    f = False
    for filme in filmes_assistidos:
        if filme[0] == nome:
            filme[indice] = dado
            mostrar_sucesso('dado alterados!')
            f = True
    if f == False:
        mostrar_erro('Algo deu errado!')

def remover_filme(filmes_assistidos):
    filme_remover = ler_entrada("Digite o nome do filme que deseja remover: ").lower().strip()
    for filme in filmes_assistidos:
        if filme[0].lower() == filme_remover:
            filmes_assistidos.remove(filme)
            salvar_filmes(filmes_assistidos)
            mostrar_sucesso("Filme " + filme[0] + " removido com sucesso!")
            return filmes_assistidos
    return filmes_assistidos

def avaliar_filme( filmes_assistidos):
    filme_avaliar = ler_entrada('Digite o nome do filme que deseja avaliar: ').lower().strip()
    for filme in filmes_assistidos:
        if filme[0].lower() ==  filme_avaliar:
            nota = ler_entrada('Digite sua nota para "' + filme[0] + '": ')
            filme[1] = nota
            salvar_filmes(filmes_assistidos)
            mostrar_sucesso('Nota ' + str(nota) + ' salva com sucesso!')
            return filmes_assistidos
    mostrar_aviso('Filme não encontrado!')
    return filmes_assistidos

def adicionar_comentario(filmes_assistidos):
    filme_comentar = ler_entrada("Digite o nome do filme que deseja comentar: ")
    for filme in filmes_assistidos:
        if filme[0].lower().strip() == filme_comentar.lower().strip():
            comentario = ler_entrada("Digite o comentário do filme: ")
            filme[4] = comentario
            salvar_filmes(filmes_assistidos)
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
                mostrar_sucesso('Este filme já está em sua lista de favoritos!')

            break

    if not encontrado:
        mostrar_aviso('Ops! filme não encontrado.')

def listar_favoritos(favoritos):
    
    if not favoritos:
       return mostrar_aviso('Não existe nenhum filme na sua lista de favoritos ainda!')
    
    resultado = ""
    for item in range(len(favoritos)):
        resultado +=f' {item+1} : {favoritos[item]}\n'
    return resultado
        
def data(filmes_assistidos):
    nome = ler_entrada('Filme que deseja registrar a data: ').lower()
    for filme in filmes_assistidos:
        if filme[0] == nome:
            data = ler_entrada('Digite a data:')
            filme[2] = data
            salvar_filmes(filmes_assistidos)
            mostrar_sucesso('Data salva com sucesso!')
            return filmes_assistidos
    mostrar_aviso('Filme não encontrado!')
    return filmes_assistidos

def streaming(filmes_assistidos):
    nome = ler_entrada('Filme que deseja registrar o streaming: ').lower()
    for filme in filmes_assistidos:
        if filme[0] == nome:
            plat = input('Escreva o nome do streaming:')
            filme[3] = plat
            salvar_filmes(filmes_assistidos)
            mostrar_sucesso('streaming salvo com sucesso!')
            return filmes_assistidos
    mostrar_aviso('Filme não encontrado!')
    return filmes_assistidos





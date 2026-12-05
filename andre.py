from estilo import(
    mostrar_sucesso
)

def adicionar_filme(filmes_assistidos,nome):
    
    filme = [str(nome), "", "", "", ""]
    filmes_assistidos.append(filme)

def listar_filmes(filmes_assistidos):
    
    for item in range(len(filmes_assistidos)):
        print(item+1,':', filmes_assistidos[item])

def buscar_filme(filmes_assistidos,buscar_nome):
    
    for filme in filmes_assistidos:
        if filme[0].lower() == buscar_nome.lower():
            return filme
    return False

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
                mostrar_sucesso('O filme',favorito,'foi adicionado a sua lista de favoritos!')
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
        

    

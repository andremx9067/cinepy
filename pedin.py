from estilo import(
    mostrar_sucesso,mostrar_aviso
)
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
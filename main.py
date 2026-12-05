import andre 
import pedin 
import pedroma
from estilo import(
    mostrar_menu,
    mostrar_sucesso,
    mostrar_erro,
    ler_entrada,
    mostrar_aviso
)

favoritos = []
filmes_assistidos = []
Executando = True

while Executando:
    mostrar_menu()
    op = ler_entrada(" ").strip()
    print('-'*50)
    
    if op == "1":
        nome = ler_entrada('Digite aqui o nome do filme: ').lower().strip()
        if nome:
            andre.adicionar_filme(filmes_assistidos, nome)
            mostrar_sucesso('Filme adicionado!')
        else:
            mostrar_erro('Erro! Digite um nome de filme válido.')
            
    elif op == '2':
        andre.listar_filmes(filmes_assistidos)
    
    elif op == '3':
        buscar_nome = ler_entrada('Digite aqui o nome do filme que deseja buscar: ').lower()
        if andre.buscar_filme(filmes_assistidos,buscar_nome):
            mostrar_sucesso('Filme encontrado!')
        else:
            mostrar_aviso('Filme não encontrado!')
    
    elif op == '4':
        pedroma.editar_filme(filmes_assistidos)

    elif op == '5':
        pedin.remover_filme(filmes_assistidos)
    
    elif op == '6':
        pedin.avaliar_filme(filmes_assistidos)
    
    elif op == '7':
        pedin.adicionar_comentario(filmes_assistidos)
    
    elif op == '8':
        favorito = ler_entrada('Digite aqui o filme que deseja favoritar: ').strip()
        andre.adicionar_favoritos(favoritos, filmes_assistidos, favorito)

    elif op == '9':
       print(andre.listar_favoritos(favoritos))

    elif op == '10':
        pedroma.data(filmes_assistidos)

    elif op == '11':
        pedroma.streaming(filmes_assistidos)
    
    elif op == '12':
        mostrar_aviso('Saindo...volte em breve!')
        Executando = False

    else:
        mostrar_aviso('Ops! parece que essa opção não existe.' )
    
    print('-'*50)


    

    

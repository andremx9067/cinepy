import lib
from estilo import(
    mostrar_menu,
    mostrar_sucesso,
    mostrar_erro,
    ler_entrada,
    mostrar_aviso,
    divisoria)

filmes_assistidos = lib.carregar_filmes()
favoritos = []
executando = True

while executando:
    mostrar_menu()
    op = ler_entrada(" ").strip()
    divisoria()
    
    if op == "1":
        nome = ler_entrada('Digite aqui o nome do filme: ').lower().strip()
        if nome:
            lib.adicionar_filme(filmes_assistidos, nome)
            mostrar_sucesso('Filme adicionado!')
        else:
            mostrar_erro('Erro! Digite um nome de filme válido.')
            
    elif op == '2':
        lib.listar_filmes(filmes_assistidos)
    
    elif op == '3':
        buscar_nome = ler_entrada('Digite aqui o nome do filme que deseja buscar: ').lower().strip()
        
        filme = lib.buscar_filme(filmes_assistidos,buscar_nome)
        if filme:
            mostrar_sucesso('Filme encontrado!')
            print(filme)
        else:
            mostrar_aviso('Filme não encontrado!')
    
    elif op == '4':
        lib.editar_filme(filmes_assistidos)

    elif op == '5':
        lib.remover_filme(filmes_assistidos)
    
    elif op == '6':
        lib.avaliar_filme(filmes_assistidos)
    
    elif op == '7':
        lib.adicionar_comentario(filmes_assistidos)
    
    elif op == '8':
        favorito = ler_entrada('Digite aqui o filme que deseja favoritar: ').strip()
        lib.adicionar_favoritos(favoritos, filmes_assistidos, favorito)

    elif op == '9':
       print(lib.listar_favoritos(favoritos))

    elif op == '10':
        lib.data(filmes_assistidos)

    elif op == '11':
        lib.streaming(filmes_assistidos)
    
    elif op == '12':
        mostrar_aviso('Saindo...volte em breve!')
        executando = False

    else:
        mostrar_aviso('Ops! parece que essa opção não existe.' )
    
    divisoria()


    

    

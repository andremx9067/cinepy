from rich.console import Console
from rich.panel import Panel

console = Console()

def mostrar_menu():
    opcoes = (
        '[bold bright_white]1 - Adicionar filme        3 - Buscar filmes          5 - Remover filme          7 - Adicionar comentário          9 - Inserir streaming[/bold bright_white]\n'            
        '[bold bright_white]2 - Listar filmes          4 - Editar filme           6 - Avaliar filme          8 - Inserir data[/bold bright_white]                  [bright_red]10 - Sair[/bright_red]\n'  

    )
    console.print(Panel(opcoes, title='CinePy', border_style='bright_yellow'))

def mostrar_sucesso(mensagem):
    console.print('[bold bright_green]' + mensagem + '[/bold bright_green]')

def mostrar_erro(mensagem):
    console.print('[bold bright_magenta]' + mensagem + '[/bold bright_magenta]')

def ler_entrada(pergunta):
    return console.input('[bold]' + pergunta + '[/bold]')

def mostrar_aviso(mensagem):
    return console.print('[bold bright_red]' + mensagem + '[/bold bright_red]')

def divisoria():
    console.rule(style='bright_yellow')
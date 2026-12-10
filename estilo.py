from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

def mostrar_menu():
    opcoes = (
        '[bold bright_white]1: Adicionar filme       2: Listar filmes[/bold bright_white]\n'
        '[bold bright_white]3: Buscar filme          4: Editar filme[/bold bright_white]\n'
        '[bold bright_white]5: Remover filme         6: Avaliar filme[/bold bright_white]\n'
        '[bold bright_white]7: Adicionar comentário  8: Favoritar filme[/bold bright_white]\n'
        '[bold bright_white]9: Listar favoritos      10: Inserir data  [bold bright_white]\n'
        '[bold bright_white]11: Inserir streaming  [/bold bright_white]  [bold red]12: Sair[/bold red]'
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
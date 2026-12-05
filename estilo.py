from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

def mostrar_menu():
    opcoes = (
        '[bold yellow]1: Adicionar filme     2: Listar filmes[/bold yellow]\n'
        '[bold yellow]3: Buscar filme        4: Editar filme[/bold yellow]\n'
        '[bold yellow]5: Remover filme       6: Avaliar filme[/bold yellow]\n'
        '[bold yellow]7 Adicionar comentário 8: Favoritar filme[/bold yellow]\n'
        '[bold yellow]9 Listar favoritos     10: Inserir data [/bold yellow]\n'
        '[bold yellow]11: Inserir streaming[/bold yellow]  [bold red]12: Sair[/bold red]'
    )
    console.print(Panel(opcoes, title='CinePy', border_style='bright_cyan'))

def mostrar_sucesso(mensagem):
    console.print('[bold bright_green]' + mensagem + '[/bold bright_green]')

def mostrar_erro(mensagem):
    console.print('[bold bright_magenta]' + mensagem + '[/bold bright_magenta]')

def ler_entrada(pergunta):
    return console.input('[bold bright_yellow]' + pergunta + '[/bold bright_yellow]')

def mostrar_aviso(mensagem):
    return console.print('[bold bright_red]' + mensagem + '[/bold bright_red]')

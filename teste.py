import random
from rich.console import Console
from rich.text import Text

console = Console()

# Listas de elementos
personagens = [
    "um cavaleiro corajoso",
    "uma princesa sábia",
    "um dragão faminto",
    "um cientista maluco",
    "um robô perdido"
]

lugares = [
    "em um castelo abandonado",
    "no topo de uma montanha",
    "em uma floresta sombria",
    "em uma nave espacial",
    "no fundo do mar"
]

acoes = [
    "encontrou",
    "lutou contra",
    "descobriu",
    "fugiu de",
    "fez amizade com"
]

objetos = [
    "uma espada mágica",
    "um livro antigo",
    "um artefato misterioso",
    "um mapa do tesouro",
    "uma chave dourada"
]

desfechos = [
    "e salvou o reino.",
    "mas acabou preso para sempre.",
    "e encontrou a felicidade.",
    "e libertou todos os prisioneiros.",
    "mas desapareceu sem deixar rastros."
]

def gerar_historia():
    personagem = random.choice(personagens)
    lugar = random.choice(lugares)
    acao = random.choice(acoes)
    objeto = random.choice(objetos)
    desfecho = random.choice(desfechos)

    # Montando texto com estilos
    texto = Text()
    texto.append(personagem, style="bold blue")
    texto.append(f" {lugar} ", style="green")
    texto.append(acao, style="bold yellow")
    texto.append(f" {objeto} ", style="magenta italic")
    texto.append(desfecho, style="cyan underline")

    return texto

if __name__ == "__main__":
    console.rule("[bold cyan]🌟 Gerador de Histórias 🌟[/bold cyan]")
    for i in range(3):  # Gera 3 histórias
        console.print(f"[red bold]História {i+1}:[/red bold] ", gerar_historia())
        console.print()
    console.rule("[bold cyan]🏁 Fim 🏁[/bold cyan]")

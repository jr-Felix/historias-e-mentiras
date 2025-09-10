import random
# Gerador de historia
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

    historia = f"{personagem} {lugar} {acao} {objeto} {desfecho}"
    return historia

if __name__ == "__main__":
    print("=== Gerador de Histórias ===\n")
    for i in range(3):  # Gera 3 histórias como exemplo
        print(f"História {i+1}: {gerar_historia()}\n")

    print("=== Fim ===")


import random
lista_jogos = []
jogos = int(input('Quantos jogos deseja jogar? '))
for c in range(jogos):
    jogo_atual = []
    while len(jogo_atual) < 6:
         numero = random.randint(1, 60)
         if numero not in jogo_atual:
            jogo_atual.append(numero)
    lista_jogos.append(jogo_atual)
for i, jogo in enumerate(lista_jogos):
    print(f'Jogo {i+1}: {jogo}')

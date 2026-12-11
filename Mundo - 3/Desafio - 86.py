# Cria cada estrutura 3x3 inicializada cpm zeros
matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

# 1. Laços para preencher cada a matriz
for linha in range(0, 3):
    for coluna in range(0, 3):
        matriz [linha] [coluna] = int(input(f'Digite um valor para [{linha}, {coluna}]: '))

print('-'*30)

# 2. Laços para mostrar a matriz formatada
for linha in range(0, 3):
    for coluna in range(0, 3):
        print(f'[{matriz[linha][coluna]:^5}]', end='')
    print() # Quebra a linha ao terminar cada fileira

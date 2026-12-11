# Cria cada estrutura 3x3 inicializada cpm zeros
matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
par = 0
soma = 0

# 1. Laços para preencher cada a matriz
for linha in range(0, 3):
    for coluna in range(0, 3):
        matriz [linha] [coluna] = int(input(f'Digite um valor para [{linha}, {coluna}]: '))
        if matriz[linha][coluna] % 2 == 0:
            par += matriz[linha][coluna]

    soma = soma + matriz[linha][2]

maior = matriz[1][coluna]
if maior < matriz[1][coluna]:
    maior = matriz[1][coluna]

print('-'*30)

# 2. Laços para mostrar a matriz formatada
for linha in range(0, 3):
    for coluna in range(0, 3):
        print(f'[{matriz[linha][coluna]:^5}]', end='')
    print() # Quebra a linha ao terminar cada fileira

print('-'*30)

print(f'A soma dos valores pares é {par}')
print(f'A soma dos valores da terceira coluna é {soma}')
print(f'O maior número da segunda linha é {maior}')
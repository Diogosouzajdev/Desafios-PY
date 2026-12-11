dados = list()
grupo = list()
resp = '[S/N]'
while True:
    dados.append(str(input('Nome: ')))
    dados.append(float(input('Peso: ')))
    resp = input('Quer continuar? [S/N] ').upper()
    grupo.append(dados[:])
    dados.clear()
    if resp == 'N':
        break

maior = menor = grupo[0][1]
for p in grupo:
    if maior < p[1]:
        maior = p[1]
    if menor > p[1]:
        menor = p[1]

print(grupo)
print('-='*30)
print(f'Voçê digitou {len(grupo)} elementos na lista')
nomes_maior = list()
nomes_menor = list()

for p in grupo:
    if p[1] == maior:
        nomes_maior.append(p[0])
    if p[1] == menor:
        nomes_menor.append(p[0])

print(f'O maior peso foi {maior} kg. Peso de, {', '.join(nomes_maior)}.')
print(f'O menor peso foi {menor} kg. Peso de , {', '.join(nomes_menor)}.')


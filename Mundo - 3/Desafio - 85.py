valores = list()
par = []
impar = []
for c in range(1, 8):
    num = int(input(f'Digite o {c}º valor: '))
    valores.append(num)
    if num % 2 == 0:
        par.append(num)
    else:
        impar.append(num)

par.sort()
impar.sort()

print('=-'*30)

print(f'Os númeeros pares digitados foram: {par}')
print(f'Os númeeros impares digitados foram: {impar}')

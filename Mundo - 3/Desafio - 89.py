notas = list()
#Cadastro do aluno
while True:
 nome = input("Digite o nome do aluno: ")
 nota1 = float(input("Digite a primeira nota: "))
 nota2 = float(input("Digite a segunda nota: "))
 #Calculando média
 media = (nota1 + nota2) / 2
 #Adicionando o cadastro na lista
 notas.append([nome, [nota1, nota2], media])
#Pergunta se o usuário quer continuar
 resp = str(input("Quer continuar? [S/N] ")).strip() .upper()
 if resp == 'N':
     break
#Lista com todas as notas e alunos cadastrados
print("-" * 30)
print(f"{'No.':<4}{'NOME':<12}{'MÉDIA':>8}")
print("-" * 30)
for i, aluno in enumerate(notas):
    print(f"{i:<4}{aluno[0]:<12}{aluno[2]:>8.1f}")
print("-" * 30)
#Mostrar na tela a nota e o aluno que o usuário escolher
while True:
    opcao =  int(input("Mostrar notas de qual aluno? (999 interrompe): "))
    print("-" * 30)
    if opcao == 999:
        break
    if 0 <= opcao < len(notas):
      print(f"Notas de {notas[opcao][0]} são {notas[opcao][1]}")
print('>>>>>> VOLTE SEMPRE! <<<<<< ')


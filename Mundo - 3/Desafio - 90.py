nome = str(input("Nome : "))
aluno = {
    'nome': nome .strip() .upper(),
    'media': float(input(f"Média de {nome}: "))
        }
if aluno['media'] >= 7:
    aluno['situacao'] = 'Aprovado'
elif aluno['media'] >= 5 and aluno['media'] <= 6.9:
    aluno['situacao'] = 'Recuperacao'
else:
    aluno['situacao'] = 'Reprovado'
print(f'Nome é igual a {aluno["nome"]}')
print(f'Média é igual a {aluno["media"]}')
print(f'Situação é igual a {aluno["situacao"]}')
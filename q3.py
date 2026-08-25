import os
os.system("cls")

nomes = []

for x in range(5):
    nome = input(f'Digite o {x+1}° nome: ')
    nomes.append(nome)

nomes.sort()

print(f'\nOs nomes digitados foram: {nomes}')

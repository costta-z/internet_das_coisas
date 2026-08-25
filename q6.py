import os
os.system("cls")

notas = []

for x in range(8):
    nota = float(input(f'Digite a nota do {x+1}° aluno: '))
    notas.append(nota)

media = sum(notas) / len(notas)
print(f'\nA média das notas é: {media:.2f}')

notas_acima_media = [nota for nota in notas if nota > media]
print(f'Notas acima da média: {notas_acima_media}')

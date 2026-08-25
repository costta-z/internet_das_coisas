import os
os.system("cls")

numeros = []

while True:
    num = float(input("Digite um número (ou digite '0' para sair): "))

    if num == 0:
        break
    else:
        numeros.append(num)

soma = sum(numeros)

print(f"\nA soma dos números digitados é: {soma}")

import os
os.system("cls")

numeros = []
quant_positivos = 0
quant_negativos = 0
soma_positivos = 0

for i in range(10):
    numero = int(input(f"Digite o {i + 1}º número: "))
    numeros.append(numero)

    if numero > 0:
        quant_positivos += 1
        soma_positivos += numero
    elif numero < 0:
        quant_negativos += 1

print("Vetor:", numeros)
print("Quantidade de números positivos:", quant_positivos)
print("Quantidade de números negativos:", quant_negativos)
print("Soma dos números positivos:", soma_positivos)

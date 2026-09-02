import os
os.system("cls")

try:
    numero = int(input("Digite um número: "))

    for i in range(1, 11):
        resultado = numero * i
        print(numero, "x", i, "=", resultado)
except ValueError:
    print("Entrada inválida! Digite apenas um número inteiro.")
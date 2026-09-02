import os
os.system("cls")

try:
    primeiro = int(input("Digite o primeiro número: "))
    segundo = int(input("Digite o segundo número: "))

    soma = primeiro + segundo
    print("Resultado da soma: ", soma)

except ValueError:
    print("Erro: digite apenas números!")
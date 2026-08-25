import os
os.system("cls")

senhas = []

while True:
    senha = int(input("Digite uma senha com 4 dígitos numericos (ou digite '0' para sair): "))
    if senha == 0:
        break
    elif len(str(senha)) != 4:
        print("Senha inválida. Digite uma senha com 4 dígitos numericos.")
    else:
        senhas.append(senha)
        print("Senha cadastrada com sucesso.")
        print(f"Senhas cadastradas: {senhas}")
import os
os.system("cls")

try:
    saldo = float(input("Digite seu saldo: "))
    saque = float(input("Digite o valor do saque: "))

    if saque <= 0:
        print("Erro: O valor do saque deve ser maior que zero.")
    elif saque > saldo:
        print("Saldo insuficiente!")
    else:
        saldo = saldo - saque
        print("Saque realizado com sucesso!")
        print(f"Saldo atual: {saldo:.2f}")
except ValueError:
    print("Erro: Digite apenas números!")
import os
os.system("cls")

try:
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    nota3 = float(input("Digite a terceira nota: "))
    media = (nota1 + nota2 + nota3) / 3
    print(f"\nA média das notas é: {media:.1f}")

    if media >= 7:
        print("\nAprovado!")
    elif media >= 5:
        print("\nRecuperação!")
    else:
        print("\nReprovado!")
except ValueError:
    print("Erro: Digite apenas números!")

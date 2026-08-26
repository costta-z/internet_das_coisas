import os
import time
import random

os.system("cls")

numero_secreto = random.randint(1, 100)
tentativas = 0

while tentativas < 5:
    numero = int(input("Digite o número secreto: "))
    tentativas += 1

    if numero == numero_secreto:
        print(f"Parabéns! Você acertou o número em {tentativas} tentativa(s).")
        break

    elif numero_secreto > numero:
        print(f"O número secreto é maior! - {tentativas} tentativa(s)")

    else:
        print(f"O número secreto é menor! - {tentativas} tentativa(s)")

    if tentativas < 5:
        time.sleep(3)
        os.system("cls")

else:
    print(f"\nVocê perdeu! O número secreto era {numero_secreto}.")

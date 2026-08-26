import os, time, random
os.system("cls")

numero_secreto = random.randint(1, 100)
tentativas = 0

while True:
    numero = int(input("Digite o número secreto: "))
    tentativas +=1
    if(numero == numero_secreto):
        print(f'Parabéns! Você acertou o número em {tentativas} tentativas.')
        break
    elif(numero_secreto > numero):
        print(f"O número secreto é maior !! - {tentativas} tentativas")
        time.sleep(3)
        os.system("cls" or "clear")
    else:
        print(f"O número secreto é menor !! - {tentativas} tentativas")
        time.sleep(3)
        os.system("cls" or "clear")
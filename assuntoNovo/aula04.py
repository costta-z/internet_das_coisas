import os
os.system("cls")

carrinho = []

while True:
    produto = float(input('Digite o valor do produto: '))
    if (produto == 0):
        break
    else:
        carrinho.append(produto)

total = sum(carrinho)
print(f'Total da compra: R${total:.2f}')
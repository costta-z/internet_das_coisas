import os
os.system("cls")

temperatura = []

for x in range(5):
    temp = float(input(f"Digite a {x+1}º Temperatura: "))
    temperatura.append(temp)

media = sum(temperatura) / len(temperatura)
menor = min(temperatura)
maior = max(temperatura)

print(f"\nA maior temperatura do dia é: {maior} °C")
print(f"\nA menor temperatura do dia é: {menor} °C")
print(f"\nA média temperatura do dia é: {media:.1f} °C")
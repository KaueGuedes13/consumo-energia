# Programa de cálculo de consumo de energia
# Autor: Kaue Guedes
# Entrada

nome = input("Digite o nome da sua Geladeira/Aparelho: ")
print("Você pode ver essa informação no manual do seu produto ou no selo que esta colado nele.")
watts = float(input("Digite o consumo em watts do seu aparelho: "))
tempo = float(input("Digite o tempo médio de uso diário desse aparelho: "))

# Processamento

consumomensal = (watts * tempo * 30) / 1000
gasto = consumomensal * 0.75

# Saída

print(f"Aparelho: {nome}")
print(f"Consumo estimado: {consumomensal}kWh/mês")
print(f"Gasto em R$ de energia aproximado: {gasto: .2f}")
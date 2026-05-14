import random

matriz = [[0 for j in range(5)] for i in range(5)]

print("Digite os valores para a matriz 5x5:")

# Entrada dos valores
for i in range(5):
    for j in range(5):
        matriz[i][j] = random.randint(1, 50)

# Impressão da matriz
print("\n------------------- MATRIZ ---------------------")

for i in range(5):
    for j in range(5):
        print(f"{matriz[i][j]:>4}", end="")
    print()

# Diagonal principal
print("\nOs elementos da diagonal principal são:")

for i in range(5):
    print(matriz[i][i])
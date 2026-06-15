matriz = []

for i in range(10):
    linha = []
    for j in range(10):
        linha.append(int(input(f'[{i}][{j}]: ')))
    matriz.append(linha)

for i in range(10):
    for j in range(10):
        print(matriz[i][j], end=' ')
    print()

soma = 0

for i in range(10):
    for j in range(i + 1):
        soma += matriz[i][j]

print(f'Soma = {soma}')
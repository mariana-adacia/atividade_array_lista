matriz = []

for i in range(4):
    linha = []
    for j in range(4):
        linha.append(float(input(f'[{i}][{j}]: ')))
    matriz.append(linha)

k = float(input('Digite k: '))

for i in range(4):
    matriz[i][i] *= k

for i in range(4):
    for j in range(4):
        print(matriz[i][j], end=' ')
    print()
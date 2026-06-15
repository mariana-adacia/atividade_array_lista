matriz = []

for i in range(20):
    linha = []
    for j in range(20):
        linha.append(float(input(f'[{i}][{j}]: ')))
    matriz.append(linha)

for i in range(20):
    diagonal = matriz[i][i]

    for j in range(20):
        matriz[i][j] = matriz[i][j] / diagonal

for i in range(20):
    for j in range(20):
        print(f'{matriz[i][j]:.2f}', end=' ')
    print()
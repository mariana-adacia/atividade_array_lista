matriz = []

for i in range(10):
    linha = []
    for j in range(30):
        linha.append(i + j)
    matriz.append(linha)

for i in range(10):
    for j in range(30):
        print(matriz[i][j], end=' ')
    print()
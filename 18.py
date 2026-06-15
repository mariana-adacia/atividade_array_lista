A = []

for i in range(15):
    linha = []
    for j in range(25):
        linha.append(float(input(f'A[{i}][{j}]: ')))
    A.append(linha)

for i in range(15):
    for j in range(25):
        print(A[i][j], end=' ')
    print()
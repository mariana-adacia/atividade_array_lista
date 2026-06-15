A = []
B = []
SOMA = []

for i in range(3):
    linha = []
    for j in range(5):
        linha.append(float(input(f'A[{i}][{j}]: ')))
    A.append(linha)

for i in range(3):
    linha = []
    for j in range(5):
        linha.append(float(input(f'B[{i}][{j}]: ')))
    B.append(linha)

for i in range(3):
    linha = []
    for j in range(5):
        linha.append(A[i][j] + B[i][j])
    SOMA.append(linha)

for i in range(3):
    for j in range(5):
        print(SOMA[i][j], end=' ')
    print()
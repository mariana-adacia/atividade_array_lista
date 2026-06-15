A = []

for i in range(10):
    linha = []
    for j in range(6):
        if i < j:
            linha.append(i / j)
        elif i == j:
            linha.append(0)
        else:
            linha.append(j / i)
    A.append(linha)

for i in range(10):
    for j in range(6):
        print(f'{A[i][j]:.2f}', end=' ')
    print()
A = []
X = []
Y = []

for i in range(20):
    linha = []
    for j in range(30):
        linha.append(int(input(f'A[{i}][{j}]: ')))
    A.append(linha)

for i in range(30):
    X.append(int(input(f'X[{i}]: ')))

for i in range(20):
    soma = 0
    for j in range(30):
        soma += A[i][j] * X[j]
    Y.append(soma)

print("Vetor Y:")
for i in range(20):
    print(Y[i])
B = []

for i in range(10):
    linha = []
    for j in range(20):
        linha.append(float(input(f'B[{i}][{j}]: ')))
    B.append(linha)

soma = 0

for j in range(20):
    soma += B[4][j]

print(soma)
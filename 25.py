MAT = []
SOMALINHA = []
TOTAL = 0

for i in range(4):
    linha = []
    for j in range(5):
        linha.append(float(input(f'[{i}][{j}]: ')))
    MAT.append(linha)

for i in range(4):
    soma = 0
    for j in range(5):
        soma += MAT[i][j]
    SOMALINHA.append(soma)

for i in range(4):
    TOTAL += SOMALINHA[i]

print(TOTAL)
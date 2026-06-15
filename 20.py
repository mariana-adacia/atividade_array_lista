tabela = []

for i in range(4):
    linha = []
    for j in range(5):
        linha.append(float(input(f'[{i}][{j}]: ')))
    tabela.append(linha)

soma_total = 0

for i in range(4):
    soma_linha = 0
    for j in range(5):
        soma_linha += tabela[i][j]
    print(f'Soma da linha {i}: {soma_linha}')
    soma_total += soma_linha

print(f'Soma total: {soma_total}')
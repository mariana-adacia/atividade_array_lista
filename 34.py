producao = []

for i in range(12):
    m1 = int(input(f'M1 mês {i+1}: '))
    m2 = int(input(f'M2 mês {i+1}: '))
    producao.append([m1, m2])

custolucro = [
    [10, 3],
    [15, 2]
]

resultado = []

for i in range(12):
    linha = []

    for j in range(2):
        soma = 0

        for k in range(2):
            soma += producao[i][k] * custolucro[k][j]

        linha.append(soma)

    resultado.append(linha)

custo_anual = 0
lucro_anual = 0

for i in range(12):
    print(
        f'Mês {i+1}: '
        f'Custo = {resultado[i][0]} mil, '
        f'Lucro = {resultado[i][1]} mil'
    )

    custo_anual += resultado[i][0]
    lucro_anual += resultado[i][1]

print(f'Custo anual = {custo_anual} mil')
print(f'Lucro anual = {lucro_anual} mil')
estoque = [
    [1200, 3700, 3737],
    [1400, 4210, 4224],
    [2000, 2240, 2444]
]

custo = [260, 420, 330]

# b) itens em cada armazém
for i in range(3):
    print(f'Armazém {i+1}: {sum(estoque[i])} itens')

# c) armazém com mais produto 2
maior = estoque[0][1]
armazem = 1

for i in range(1, 3):
    if estoque[i][1] > maior:
        maior = estoque[i][1]
        armazem = i + 1

print(f'Armazém com mais Produto 2: {armazem}')

# d.1) custo de cada produto em cada armazém
for i in range(3):
    for j in range(3):
        print(f'Armazém {i+1}, Produto {j+1}: R$ {estoque[i][j] * custo[j]:.2f}')

# d.2) custo total em cada armazém
for i in range(3):
    total = 0
    for j in range(3):
        total += estoque[i][j] * custo[j]
    print(f'Armazém {i+1}: R$ {total:.2f}')

# d.3) custo total de cada produto
for j in range(3):
    total = 0
    for i in range(3):
        total += estoque[i][j] * custo[j]
    print(f'Produto {j+1}: R$ {total:.2f}')
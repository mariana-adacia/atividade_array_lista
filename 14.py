lista_qtd = []
lista_preco = []
faturamento = 0

for i in range(100):
    num = int(input(f'quantidade {i+1}: '))
    lista_qtd.append(num)

for i in range(100):
    preco = float(input(f'Preço {i+1}: '))
    lista_preco.append(preco)

for i in range(100):
    faturamento += lista_qtd[i] * lista_preco[i]

print(f'Faturamento total: R$ {faturamento:.2f}')
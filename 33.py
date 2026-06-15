QUANT = []

for i in range(10):
    linha = []
    for j in range(10):
        linha.append(int(input(f'[{i}][{j}]: ')))
    QUANT.append(linha)

a = 0
for i in range(10):
    a += QUANT[i][0] ** 2

b = 0
for j in range(10):
    b += QUANT[1][j] ** 3

c = 0
for i in range(10):
    c += QUANT[i][i]

d = 0
for i in range(10):
    for j in range(10):
        d += QUANT[i][j]

print("A =", a)
print("B =", b)
print("C =", c)
print("D =", d)
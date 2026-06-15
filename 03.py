notas = []
soma = 0

for i in range(10):
    nota = float(input(f'Digite a {i+1}° nota: '))
    notas.append(nota)
    soma += nota

media = soma / 10

contador = 0

for nota in notas:
    if nota > media:
        contador += 1

print(f'A média das notas é {media}')
print(f'{contador} notas estão acima da média!')
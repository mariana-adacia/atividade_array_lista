notas = []
soma = 0

for i in range(30):
    nota = float(input(f'Digite a nota do aluno {i+1}: '))
    notas.append(nota)
    soma += nota

media = soma / 30

maior = max(notas)
menor = min(notas)

abaixo_media = 0

for nota in notas:
    if nota < media:
        abaixo_media += 1

print(f'Maior nota: {maior}')
print(f'Menor nota: {menor}')
print(f'Média da turma: {media:.2f}')
print(f'Quantidade de notas abaixo da média: {abaixo_media}')
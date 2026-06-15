frase = str(input('Digite uma frase com até 50 caracteres: ')).upper()

espaços_em_branco = frase.count(" ")
qtd_A = frase.count('A')

print(f'Existem {espaços_em_branco} espaços em branco na frase e {qtd_A} letras A na frase')


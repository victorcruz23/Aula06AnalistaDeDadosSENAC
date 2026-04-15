answer = "S"
valor = 0
desconto = valor * 0,1

while answer != "N":
    i = float(input('Informe o valor da Venda: '))
if valor > 1000:
    print (f'Valor do desconto de R$: {desconto}, Valor total R$: {desconto + valor}')
else:
    print (f'O valor total é de R$: {valor}')

valor += i
answer = input ("Continuar a digitar? [S/N] ").upper().strip()[0]


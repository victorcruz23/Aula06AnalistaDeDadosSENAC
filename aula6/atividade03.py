answer = "S"
valor = 0
desconto = valor * 0.1

while answer != "N":
    i = float(input('Informe o valor da Venda: '))
    valor = i
    if valor > 1000:
        print (f'Valor do desconto de R$: {valor * 0.1}, Valor total R$: {valor - (valor * 0.1)}')
    else:
        print (f'O valor total é de R$: {valor}')
    answer = input ("Continuar a digitar? [S/N] ").upper().strip()[0]




# Estrutura de repetição While

#Numeros até 10

# c = 1
# while c <= 10:
#     print (c)
#     c += 1

# Exemplo 2

# n = 1
# soma = 0
# while n != 0:
#     n = int(input("Digite o número: "))
#     soma += n

# print (f'O total é {soma}')

# Exemplo 3

answer = "S"
sum = 0

while answer != "N":
    i = int(input('Informe o número: '))
    sum += i
    answer = input ("Continuar a digitar? [S/N] ").upper().strip()[0]

print (f'O total é {sum}')
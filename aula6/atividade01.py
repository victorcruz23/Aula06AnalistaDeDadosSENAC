# print ("hello world")

soma = 0

for average in range (10):
    print (f'\nAluno {average+1}')
    nota1 = float(input("Informe a nota1: "))
    nota2 = float(input("Informe a nota2: "))
    nota3 = float(input("Informe a nota3: "))
    nota4 = float(input("Informe a nota4: "))
    media = (nota1 + nota2 + nota3 + nota4) / 4
    print (f'A média do Aluno {average+1} é {media}')


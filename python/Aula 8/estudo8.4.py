import random
n= input('Digite o nome do aluno 1:')
n2= input('Digite o nome do aluno 2:')
n3= input('Digite o nome do aluno 3:')
n4= input('Digite o nome do aluno 4:')
lista= [n,n2,n3,n4]
#ao fazer uma lista é necessario colocar entre [ ]
escolhido = random.choice (lista)
print('O aluno escolhido foi {}'.format(escolhido))
#crie um programa queleia um numero inteiro e mostre na tela se ele é par ou impar
n = int (input ('Digite um número:'))
if (n%2) == 0 :
    print ('O número {} é par!' .format (n))
else:
    print ('O número {} é impar!' .format (n))
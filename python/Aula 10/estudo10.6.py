n = int (input('numero:'))
n1 = int (input('numero:'))
n2 = int (input('numero:'))

menor = n 
if n1 < n and n1 < n2 :
    menor = n1
if n2 < n and n2 < n1 :
    menor = n2

maior = n 
if n1 > n and n1 > n2 :
    maior = n1
if n2 > n and n2 > n1 :
    maior = n2 

print ('O maior número é {} e o menor número é {}' .format (maior,menor))
# n = str (input('Digite um número de 0 à 9999:')).strip()
# unidades = n[3]
# dezena = n[2]
# centena = n[1]
# milhar = n[0]
# print ('Unidade = {} \n Dezena = {} \n Centena = {} \n Milhar = {}'.format (unidades , dezena , centena, milhar)) 
# VAI DA ERRO! modo matematico:
num = int(input('Digite um número de 0 a 9999: '))
u = num // 1 % 10
d = num // 10 % 10 
c = num // 100 %10 
m = num // 1000 % 10 
print ( 'Unidade = {} \n Dezena = {} \n Centena = {} \n Milhar = {}'.format (u,d,c,m))
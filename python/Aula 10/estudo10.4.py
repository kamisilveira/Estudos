d = float (input('Qual a distância em KM:'))

'''if d <= 200:
    p = 0.5*d
else:
    p= 0.45*d'''

p= d*0.50 if d <= 200 else d*0.45
print ('A passagem é de R${:.2f}' .format (p))
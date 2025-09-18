# leia o comprimento do cateto oposto e do cateto adjacente de um triangulo retangulo e calcule comprimento da hipotenusa
import math
co= float(input('Comprimento do cateto oposto: '))
ca= float (input('Comprimento do cateto adjacente: '))
hipotenusa= math.hypot (co,ca)
print('O valor da hipotenusa deste triângulo retângulo é {:.2f}' .format(hipotenusa))
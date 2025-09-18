#leia o preço e mostre 5% de desconto
preço=float(input('Valor do produto: '))
d=(5*preço)/100
valor=preço-d
print('O valor desse produto com 5 porcento de desconto é de {}'.format(valor))
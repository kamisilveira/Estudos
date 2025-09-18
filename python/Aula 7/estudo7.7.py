#leia a altura e largura da parede e fale quantos litros de tinta é necessario 1l= area 2m²
b=float(input('Digite a largura da parede: '))
h=float(input('Digite a altura da parede: '))
a=b*h
l=a/2
print('Para uma parede com {:.2f}m² é necessário {} litros de tinta'.format(a,l))
v = int (input ('Qual a velocidade do seu carro: '))
m = 7*(v-80)
if v <= 80:
    print('Tudo certo! Você não foi multado')
else:
    print ('Seu carro foi multado! {} km/h a multa será de R$ {}'.format(v,m))
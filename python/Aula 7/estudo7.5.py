#converter reais em dolares
reais=float(input('Quanto dinheiro você tem em sua carteira? R$'))
dolar=5.77
rd=reais/dolar
print("Com {} R$ você consegue comprar {:.2f} US$".format(reais,rd))
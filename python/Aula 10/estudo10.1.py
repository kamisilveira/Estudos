from random import randint
n = randint (0,5)
adn = int ( input('Advinhe o número que estou pensando entre 0 e 5 :'))
if adn == n : 
    print ('Uau! Você é um otimo advinhador, {} é realmente o número que eu estava pensando'. format (n))
else:
    print ('Que pena.. o número que eu estava pensando é {}'.format(n))
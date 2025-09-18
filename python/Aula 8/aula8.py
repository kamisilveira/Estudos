#import*** | from***import***

from math import sqrt,floor,ceil
num=int(input('Digite um número: '))
raiz= sqrt(num)
print('A raiz quadrada de {} é {:.2f}'.format(num,raiz))
print ('A raiz quadrada de {} arredondada para cima é {}'.format(num,ceil(raiz)))
print ('A raiz quadrada de {} arredondada para baixo é {}'.format(num,floor(raiz)))

print('-'*6,'Outra forma', '-'*6)

import math
num=int(input('Digite um número: '))
raiz= math.sqrt(num)
print('A raiz quadrada de {} é {:.2f}'.format(num,raiz))
print ('A raiz quadrada de {} arredondada para cima é {}'.format(num,math.ceil(raiz)))
print ('A raiz quadrada de {} arredondada para baixo é {}'.format(num,math.floor(raiz)))
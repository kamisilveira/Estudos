f = str(input('Digite uma frase: ')).strip()
a1 = f.lower()
a2 = a1.count('a')
a3 = a1.find('a')+1
a4 = a1.rfind ('a')+1
print('Existe {} letras A na frase. A primeira letra A esta na posição {}. A ultima na posição {}'. format(a2,a3,a4))

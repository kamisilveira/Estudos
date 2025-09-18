frase = ('Damião foi até Busan')
print (frase[0])
print (frase[0:7])
print (frase[8:10])
#[8:10] vai aparecer o que tiver entre o espaço 8 e 10 
print (frase[7:11])
print (frase[7:20:2])
#ele vai mostrar os espaços entre 7:20 porém de 2 em 2
print (frase[:20])
#ele vao automaticamente do 0 até onde vc colocar
print (frase[16:])
#ele vai do 16 até o final da frase
print (frase[7::3])
# x(onde começar) : x(onde terminar) : x(quantas casas pularem) 
print (len(frase))
#mostrar quantos espaços tem o objeto frase 
print (frase.count('a')) 
print (frase.count('a',0,7))
# "a" é diferente de "ã" ou "A"
print (frase.find('até'))
print (frase.find('é'))
print (frase.find('xion')) 
#-1 = a não existe
print ('Busan' in frase)
print (frase.replace('Busan','Rio de Janeiro'))
print (frase.upper())
print (frase.lower())
print (frase.capitalize()) 
#vai deixar tudo minusculo só a primeira em maiuscula
print (frase.title())
frase2 = ('   Xion te amo   ')
print (frase2.strip())
print (frase2.rstrip())
print (frase2.lstrip( ))
print (frase.split()) #divide a frase em lista
print ('-'.join(frase))
frase3 = ['Maria','João','Carlos']
print ('>'.join(frase3))
print ('''Para escrever um texto enorme dentro de um 
print só e colocando espaços blabla é só colocar 3 aspas ''')
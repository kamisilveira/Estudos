#Leia o nome completo da pessoa 1. letras maiusculas 2. minusculas 3. quantas letras tem sem considerar os espaços 4. quantas letras tem o primeiro nome 
nome = str(input('Digite seu nome completo: ')).strip()
mais = nome.upper()
men = nome.lower()
cn = len (nome)-nome.count(' ')
n1 = nome.split()
n2 = len (n1[0])
print (''' Analisando o nome {}, ele ficará assim com todas as letras em maiúsculo {} \n assim com todas as letras em minúsculas {} \n O nome completo tem {} letras \n O primeiro nome tem {} letras'''. format ( nome, mais, men, cn, n2))
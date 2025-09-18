#tua cidade começa com santo?
cid = str(input('Digite o nome da sua cidade: ')).strip()
dc = cid.split()
s = 'santo' in dc[0].lower() 
print ('A cidade {} começa com  Santo? {}'.format(cid,s))
print (cid.lower()[:5] == 'santo')
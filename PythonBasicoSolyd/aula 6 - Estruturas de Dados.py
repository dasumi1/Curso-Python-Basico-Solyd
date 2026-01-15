minha_lista = ["Joao", "Thais" ] #Lista
minha_tupla = ('Joao', 'Gui') #Tupla
meu_dicionario = {'nome': 'guilherme', 'idade': 45} #Dicionario
meu_conjunto = {'Gui', 'Joao'} #conjunto/set

lista = []
tupla = ()
diciionario = {} # dict()
conjunto = set()

for nome in minha_tupla:
    print(nome)

minha_tupla = ('Gui', 'Joaoa')
print(minha_tupla)

if 'Gui' in minha_tupla:
    print('Gui está na tupla')
else:
    print('Gui nao esta na tupla')

print(meu_dicionario['nome'])
print(len(meu_dicionario)) #descobrir tamanho

for valores in meu_dicionario.values():
    print(valores)

for valores in meu_dicionario.keys():
    print(valores)

meu_dicionario['nome'] = 'Anonimo'
meu_dicionario['endereco'] = 'rrrrrrrrrrr'
print(meu_dicionario)

meu_conjunto.add('Maria')
meu_conjunto.remove('Joao')

if 'Maria' in meu_conjunto:
     print('maria esta no conjunto')

loucura = [(1,2), (3,4), (5,6), ({'joao', 'maria'}, {'gabriel'})]
print(loucura)
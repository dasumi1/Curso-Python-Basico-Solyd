nomes = ['Hugo', 'Fernanda', 'Maria', 'Judas']
lista_de_numeros = range(5, 10)

for nome in nomes:
    print(nome)

for item in lista_de_numeros:
    print(item)

for item in range(4):
    print(nomes[item])

for item in range(len(nomes)):
    print(nomes[item])
    nomes.append('oi')

print(nomes)

palavra = "PIOPI PIPIOPOP"
for letra in palavra:
    print(letra)

i = 0
while i < 10:
    print('i ainda é menor que 10', i)
    i += 1

lista_frutas = ['maca', 'pera', 'uva', 'laranja', 'jaca']
cont = 0

for fruta in lista_frutas:
    cont += 1

print(cont)

num = 0

while True:
    print(num)
    if num == 20:
        break
    num +=1
''''quantidade_convidados = int(input("Quantos convidados? "))
lista_convidados = []

for i in range(quantidade_convidados):
    nome = input('qual o nome do convidado? ')
    lista_convidados.append(nome)

print('Lista de convidados: ')
for i in lista_convidados:
    print(i)
'''''

quantidade_convidados = int(input("Quantos convidados? "))
lista_convidados = []
i = 0

while i < quantidade_convidados:
    nome = input('qual o nome do convidado? ')
    lista_convidados.append(nome)
    i += 1

print('Lista de convidados: ')
for i in lista_convidados:
    print(i)

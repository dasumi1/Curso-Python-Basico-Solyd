nome = 'danely'
idade = 21
altura = 1.75
frase = nome + ' tem ' + str(idade) + ' anos e '+ str(altura) + ' de altura'

print(nome, 'tem', idade, 'anos e', altura, 'de altura')
print(nome + ' tem ' + str(idade) + ' anos e '+ str(altura) + ' de altura')
print(frase)

'''
tipo_nome = type(nome)
tipo_idade = type(idade)
tipo_altura = type(altura)

print(nome)
print(idade)
print(altura)

print(tipo_nome)
print(tipo_idade)
print(tipo_altura)
'''

nome2 = input('Digite seu nome: ')
idade2 = input('Digite sua idade: ')
altura2 = input('Digite sua altura: ')
print(nome2, 'tem', idade2, 'e', altura2, 'de altura')
print(type(nome2), type(idade2), type(altura2))

num1 = 27
num2 = 22
num3 = 4
resultado = num1 + num2 / num3
potencia = num1 ** num2
raizquadrada = num1 ** (1 / 2)

print(resultado)
print(potencia)
print(raizquadrada)
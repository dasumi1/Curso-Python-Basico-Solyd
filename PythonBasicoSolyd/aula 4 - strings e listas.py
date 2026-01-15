frase = "oieeeee"
lista = ['Ana', 'Maria', 'João']
lista.append("Cacatua")
lista.insert(1, "Pedro")
frase_separada = frase.split('e')
frase_nova = frase + 'Atchim' #concatenando strings

print(lista)
print(lista[-1:-4:-1])
print(frase[2:6:2])
print(frase[-1])
print(frase[::-1])
print(lista.count("Pedro"))
print(len(frase))
print(frase_separada)
print(frase_nova)
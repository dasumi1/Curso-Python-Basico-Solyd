arquivo = open('arquivo.txt', 'r')

type(print(arquivo))
print(arquivo)

"""
for i in range(10):
    arquivo.write("bbbbb " + str(i)+"\n")
"""
for linha in arquivo:
    print(linha)
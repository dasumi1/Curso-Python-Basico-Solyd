import time

''''
try:
    a = 1200 / 0
except ZeroDivisionError:
    print("Divisao por zero! Inválido")

try:
    asdada()
except Exception as erro:
    print("Aconteceu algum erro", erro)
'''''

def abre_arquivo(): #tentará abrir o arquivo até ele existir
    try:
        arquivo = open('arquivodoido.txt')
        return True
    except Exception as erro:
        print("Aconteceu algum erro", erro)
        return False

while not abre_arquivo():
        print("Tentando abrir arquivo")
        time.sleep(5) #tentará abrir arquivo de 5 em 5 seg

print("Finalmente abriu o arquivo")
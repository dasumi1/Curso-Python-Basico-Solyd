def soma (a, b):
    resp = a + b
    return resp

retorno = soma (1.56, 2.1234)
print(retorno)

def imprime_oi():
    print('oi')

imprime_oi()
imprime_oi()

def tem_sete_itens(argumento):
    if len(argumento) == 7:
        return True
    else:
        return False

print(tem_sete_itens("peopsodsaodpsoap"))
if tem_sete_itens("pessosodsaodpsoap"):
    print("realmente tem 7 letras")
else:
    print("nao tem 7 letras")

if tem_sete_itens([1,2,3,4,5,6,7]):
    print("realmente tem 7 itens")
else:
    print("nao tem 7 itens")
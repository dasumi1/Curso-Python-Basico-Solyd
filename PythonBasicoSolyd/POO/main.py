from veiculo import Veiculo
from carro import Carro
caminhao_rosa = Veiculo('rosa', 6, 'ford', 10)

print(caminhao_rosa)
print(caminhao_rosa.rodas, caminhao_rosa.cor, caminhao_rosa.marca, caminhao_rosa.tanque)
print(type(caminhao_rosa))
print(type(caminhao_rosa.rodas))


carro_azul = Carro('azul', 'ford', 30)
print(carro_azul.marca, carro_azul.rodas, carro_azul.cor, carro_azul.tanque)
carro_azul.abastecer(23)
print(carro_azul.tanque)
carro_azul.abastecer(23)
print(carro_azul.tanque)

caminhao_rosa.abastecer(100)
print(caminhao_rosa.tanque)
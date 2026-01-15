from veiculo import Veiculo

class Carro(Veiculo):
    def __init__(self, cor, marca, tanque):
        Veiculo.__init__(self, cor, 4, marca, tanque)

    def abastecer(self, litros): #ssopreposicao de metodos -> esse abastecer valera somente para carros
        if self.tanque + litros > 50:
            print("Erro. Tanque cheio.")
        else:
            self.tanque += litros
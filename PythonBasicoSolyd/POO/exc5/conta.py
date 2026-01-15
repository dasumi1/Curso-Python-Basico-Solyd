from cliente import Cliente

class Conta(Cliente):
    def __init__(self, cliente, saldo, limite):
        self.cliente = cliente
        self.saldo = saldo
        self.limite = limite

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
        else:
            print("Valor insuficiente")

    def sacar(self, valor):
        if self.saldo < valor:
            print("saldo insuficiente")
        else:
            self.saldo -= valor

    def consultar_saldo(self):
        return print(self.saldo)
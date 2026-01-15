from cliente import Cliente
from conta import Conta

cliente1 = Cliente('Nora', "22222-3", 45)
conta1 = Conta(cliente1, 300, 1000)

conta1.depositar(100)
print(conta1.saldo)
conta1.sacar(1000)
print(conta1.saldo)
conta1.consultar_saldo()
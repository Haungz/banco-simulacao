from Classes.Cliente import Cliente
from Classes.Conta import Conta

cliente1 = Cliente("12345678900", "Ana Silva", "Rua A, 123")
cliente2 = Cliente("98765432100", "Carlos Souza", "Avenida B, 456")
cliente3 = Cliente("55566677788", "Mariana Lima", "Travessa C, 789")
cliente4 = Cliente("44433322211", "Pedro Alves", "Alameda D, 101")

conta1 = Conta([cliente1, cliente2], 111, 0) # Conta com dois clientes
conta2 = Conta([cliente3, cliente4], 222, 500)       # Conta com um cliente

conta1.depositar(1000)
conta1.sacar(250)
conta2.depositar(300)
conta2.sacar(100)
conta1.transfere_valor(conta2, 400)

#print(f"Dados do Cliente 1: {cliente1.nome}, CPF: {cliente1.cpf}, Endereço: {cliente1.endereco}")
#print(f"Dados do Cliente 2: {cliente2.nome}, CPF: {cliente2.cpf}, Endereço: {cliente2.endereco}")

conta1.extrato.gerar_extrato(conta1)
conta2.extrato.gerar_extrato(conta2)
conta1.consultar_saldo()
conta2.consultar_saldo()
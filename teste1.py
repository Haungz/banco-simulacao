from Classes.Cliente import Cliente
from Classes.Conta import Conta
from Classes.ContaEspecial import ContaEspecial
from Classes.ContaRemuneradaPoupanca import ContaRemuneradaPoupanca

cliente1 = Cliente("12345678900", "Ana Silva", "Rua A, 123")
cliente2 = Cliente("98765432100", "Carlos Souza", "Avenida B, 456")
cliente3 = Cliente("55566677788", "Mariana Lima", "Travessa C, 789")
cliente4 = Cliente("44433322211", "Pedro Alves", "Alameda D, 101")

conta1 = Conta([cliente1, cliente2], 111, 0) # Conta com dois clientes
conta2 = Conta([cliente3, cliente4], 222, 500)       # Conta com um cliente
conta3 = ContaEspecial(cliente3, 333, 2000, 1000) # Conta Especial com limite de 1000
conta4 = ContaRemuneradaPoupanca(cliente4, 444, 2000, 0.1) # Conta Remunerada Poupança com taxa de 0.1% ao mês

conta1.depositar(1000)
conta1.sacar(250)
conta2.depositar(300)
conta2.sacar(100)
conta1.transfere_valor(conta2, 400)

conta3.depositar(800)
conta3.sacar(5000)
conta4.remuneraConta()

conta1.extrato.gerar_extrato(conta1)
conta2.extrato.gerar_extrato(conta2)
conta3.extrato.gerar_extrato(conta3)
conta4.extrato.gerar_extrato(conta4)
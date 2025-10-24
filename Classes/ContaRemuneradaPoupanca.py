from Classes.Poupanca import Poupanca


class ContaRemuneradaPoupanca(Poupanca):

	def __init__(self, clientes, numero, saldo, taxa_remuneracao):
		super().__init__(clientes, numero, saldo)  # Inicializa Conta através de Poupanca
		self.taxa_remuneracao = taxa_remuneracao

	def remuneraConta(self):	
		self.saldo += self.saldo * (self.taxa_remuneracao / 30) # Remunera diariamente com base na taxa mensal
			
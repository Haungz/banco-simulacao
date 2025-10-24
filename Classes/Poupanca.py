from Classes.Conta import Conta

class Poupanca(Conta):
	
	def __init__(self, clientes, numero, saldo, taxa_remuneracao=0.01):
		super().__init__(clientes, numero, saldo)
		self.taxa_remuneracao = taxa_remuneracao

	def remuneraConta(self):
		self.saldo += self.saldo * self.taxa_remuneracao
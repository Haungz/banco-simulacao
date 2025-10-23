from Classes.Conta import Conta
import datetime


class ContaEspecial(Conta):

	def __init__(self, clientes, numero, saldo,limite):
		super().__init__(clientes, numero, saldo,)
		self.limite = limite
		
	def sacar(self, valor):
		if (self.saldo + self.limite) < valor:
			print("Saldo insuficiente!")
			return False
		else:
			self.saldo -= valor
			if (self.saldo < 0):
				self.limite += self.saldo  # Reduz o limite disponível
			self.extrato.transacoes.append(["Saque", valor, datetime.datetime.now()])
			return True
import datetime
from Classes.Extrato import Extrato


class Conta:


	def __init__(self, clientes, numero, saldo):
		self.clientes = clientes  # Lista de objetos Cliente
		self.numero = numero
		self.saldo = saldo
		self.data_abertura = datetime.datetime.now()
		self.extrato = Extrato()

	def depositar(self, valor):
		self.saldo += valor
		self.extrato.transacoes.append(["Depósito", valor, datetime.datetime.now()])

	def sacar(self, valor):
		if self.saldo < valor:
			return False
		else:
			self.saldo -= valor
			self.extrato.transacoes.append(["Saque", valor, datetime.datetime.now()])
			return True
	
	def transfere_valor(self, conta_destino, valor):
		if self.saldo < valor:
			return "Saldo insuficiente"
		else:
			conta_destino.depositar(valor)
			self.saldo -= valor
			self.extrato.transacoes.append(["Transferência", valor, datetime.datetime.now()])
			return "Transferência realizada com sucesso"

	def consultar_saldo(self):
		print(f"Numero da conta: {self.numero}")
		print(f"Saldo atual: R$ {self.saldo:10.2f}")
			
	


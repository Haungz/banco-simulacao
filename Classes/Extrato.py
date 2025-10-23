class Extrato:

	def __init__(self):
		self.transacoes = []

	def gerar_extrato(self, conta):
		print(f"Extrato da Conta {conta.numero}:\n")
		for tran in self.transacoes:
			print(f"{tran[0]:15s} {tran[1]:10.2f} {tran[2].strftime('%d/%b/%y')}")

		print(f"\nSaldo atual: {conta.saldo:.2f}\n")
			
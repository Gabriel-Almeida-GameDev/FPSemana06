class Pagamento():
    metodo = ""

    def __init__(self, metodo):
        self.metodo = metodo

    def processar_pagamento(self):
        return self.metodo 
    
class CartaoCredito(Pagamento):
    numero_cartao = ""
    nome_titular = ""
    validade = ""
    ccv = ""

    def __init__(self, numero_cartao, nome_titular, validade, ccv):
        self.numero_cartao = numero_cartao
        self.nome_titular = nome_titular
        self.validade = validade
        self.ccv = ccv
        super().__init__(metodo = "Cartão de Crédito")

    def processar_pagamento(self):
        return self.numero_cartao
    
class PayPal(Pagamento):
    email = ""

    def __init__(self, email):
        self.email = email
        super().__init__(metodo = "PayPal")

    def processar_pagamento(self):
        return self.email
    
class TransferenciaBancaria(Pagamento):
    banco = ""
    agencia = ""
    conta = ""

    def __init__(self, banco, agencia, conta):
        self.banco = banco
        self.agencia = agencia
        self.conta = conta
        super().__init__(metodo = "Transferência Bancária")

    def processar_pagamento(self):
        return "banco: " + self.banco, "conta: " + self.conta
    
def realizar_pagamento(pagamento, quantidade):
    info_1 = pagamento.processar_pagamento()
    info_2 = []
    info_3a = ""
    info_3b = ""
    info_alt = ""

    if (len(pagamento.processar_pagamento())) == 2:

        for item1 in pagamento.processar_pagamento():
            info_2.append(item1)
        info_3a, info_3b = info_2

        print("€", quantidade , "com", pagamento.metodo, " (", info_3a, ",", info_3b, ")")

    else:
        for item2 in pagamento.processar_pagamento():
            info_alt += item2
        print("€", quantidade , "com", pagamento.metodo, " (", info_1, ")")
        
cartao_credito = CartaoCredito(numero_cartao = "1234 5678 9012 3456", nome_titular = "João Silva", validade = "12/25", ccv = "123")

paypal = PayPal(email = "joao.silva@email.com")

transferencia = TransferenciaBancaria(banco = "Banco Central", agencia = "1234", conta = "12345678")


realizar_pagamento(cartao_credito, 150.00)

realizar_pagamento(paypal, 200.00)

realizar_pagamento(transferencia, 300.00)

"""
    if pagamento.processar_pagamento() == ""
"""
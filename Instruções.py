"""
Prepare um repositório com o nome FPSemana06 para o exercício. Adicione ao repositório um ficheiro .git ignore apropriado e um ficheiro README.md;
Adicione o script pagamento.py ao repositório. Implemente uma classe base denominada Pagamento com um método processar_pagamento, e três classes, CartaoCredito, PayPal e TransferenciaBancaria, que herdam da classe Pagamento e implementam o método_processar.
Crie uma função realizar_pagamento que aceite um objeto do tipo Pagamento e chame o método processar_pagamento,
teste o funcionamento da sua implementação:

Input:
cartao_credito = CartaoCredito(numero_cartao = "1234 5678 9012 3456", nome_titular = "João Silva", validade = "12/25", ccv = "123")
paypal = PayPal(email = "joao.silva@gmail.com")
transferencia = TransderenciaBancaria(banco = "Banco Central", agencia = "1234", conta = "12345678")

realizar_pagamento(cartao_credito, 150.00)
realizar_pagamento(paypal, 200.00)
realizar_pagamento(transferencia, 300.00)

Output:
€150.00 com Cartão de Crédito (1234 5678 9012 3456)
€200.00 com PayPal (e-mail: joao.silva@gmail.com)
€300.00 com Transferência Bancária (banco: Banco Central, conta: 12345678)
"""
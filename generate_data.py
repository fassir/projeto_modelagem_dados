"""
Este script gera automaticamente milhares de comandos SQL para popular o banco de dados do projeto e-commerce.
Ele cria o arquivo 'data.sql' com inserções para todas as tabelas principais do modelo lógico.

Como executar:
1. Certifique-se de ter o Python instalado.
2. Salve este arquivo como 'generate_data.py' no diretório do projeto.
3. Execute no terminal/cmd:
   python generate_data.py
4. O arquivo 'data.sql' será gerado no mesmo diretório, pronto para ser importado no banco de dados.

Não são necessárias bibliotecas externas.
"""

# Este script não precisa de nenhuma biblioteca externa.
# Apenas Python padrão (open, range, f-string).

with open("data.sql", "w", encoding="utf-8") as f:
    # Clientes PF
    for i in range(1, 1500):
        f.write(f"INSERT INTO Cliente (id_cliente, nome, email, tipo_cliente) VALUES ({i}, 'ClientePF{i}', 'pf{i}@email.com', 'PF');\n")
        f.write(f"INSERT INTO ClientePF (id_cliente, cpf, data_nascimento) VALUES ({i}, '{i:03d}.{i:03d}.{i:03d}-00', '1991-01-{(i%28)+1:02d}');\n")
    # Clientes PJ
    for i in range(1500, 2000):
        f.write(f"INSERT INTO Cliente (id_cliente, nome, email, tipo_cliente) VALUES ({i}, 'ClientePJ{i}', 'pj{i}@email.com', 'PJ');\n")
        f.write(f"INSERT INTO ClientePJ (id_cliente, cnpj, razao_social) VALUES ({i}, '00.000.000/{i:04d}-00', 'EmpresaPJ{i}');\n")
    # Produtos
    for i in range(1, 1000):
        fornecedor_id = (i % 3) + 1
        f.write(f"INSERT INTO Produto (id_produto, nome, descricao, preco, id_fornecedor) VALUES ({i}, 'Produto{i}', 'Descrição Produto{i}', {100 + i % 500:.2f}, {fornecedor_id});\n")
        f.write(f"INSERT INTO Estoque (id_estoque, id_produto, quantidade) VALUES ({i}, {i}, {(i % 100) + 1});\n")
    # Pedidos, Pagamentos, Entregas, PedidoProduto
    pedido_id = 1
    pagamento_id = 1
    entrega_id = 1
    for i in range(1, 1500):
        for j in range(2):  # 2 pedidos por cliente
            f.write(f"INSERT INTO Pedido (id_pedido, id_cliente, data_pedido, status) VALUES ({pedido_id}, {i}, '2024-06-{(pedido_id%28)+1:02d}', 'Processando');\n")
            f.write(f"INSERT INTO Pagamento (id_pagamento, id_cliente, tipo_pagamento, detalhes) VALUES ({pagamento_id}, {i}, 'Cartão de Crédito', 'Visa final {pagamento_id:04d}');\n")
            f.write(f"INSERT INTO Entrega (id_entrega, id_pedido, status, codigo_rastreio) VALUES ({entrega_id}, {pedido_id}, 'Aguardando envio', 'TRK{entrega_id:06d}');\n")
            # PedidoProduto: 3 produtos por pedido
            for k in range(3):
                prod_id = 1 + ((pedido_id + k) % 999)
                preco = 100 + prod_id % 500
                f.write(f"INSERT INTO PedidoProduto (id_pedido, id_produto, quantidade, preco_unitario) VALUES ({pedido_id}, {prod_id}, {((pedido_id+k)%5)+1}, {preco:.2f});\n")
            pedido_id += 1
            pagamento_id += 1
            entrega_id += 1

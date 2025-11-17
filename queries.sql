-- Quantos pedidos foram feitos por cada cliente?
SELECT c.id_cliente, c.nome, COUNT(p.id_pedido) AS total_pedidos
FROM Cliente c
LEFT JOIN Pedido p ON c.id_cliente = p.id_cliente
GROUP BY c.id_cliente, c.nome
ORDER BY total_pedidos DESC;

-- Algum vendedor também é fornecedor?
SELECT v.id_vendedor, v.nome
FROM Vendedor v
INNER JOIN Fornecedor f ON v.nome = f.nome AND v.contato = f.contato;

-- Relação de produtos, fornecedores e estoques
SELECT pr.id_produto, pr.nome AS produto, f.nome AS fornecedor, e.quantidade AS estoque
FROM Produto pr
INNER JOIN Fornecedor f ON pr.id_fornecedor = f.id_fornecedor
INNER JOIN Estoque e ON pr.id_produto = e.id_produto
ORDER BY e.quantidade DESC;

-- Relação de nomes dos fornecedores e nomes dos produtos
SELECT f.nome AS fornecedor, pr.nome AS produto
FROM Fornecedor f
INNER JOIN Produto pr ON pr.id_fornecedor = f.id_fornecedor
ORDER BY f.nome, pr.nome;

-- Recuperações simples: lista de pedidos e status
SELECT id_pedido, id_cliente, status, data_pedido
FROM Pedido
ORDER BY data_pedido DESC;

-- Filtros: produtos com preço acima de 500
SELECT id_produto, nome, preco
FROM Produto
WHERE preco > 500
ORDER BY preco DESC;

-- Expressão para atributo derivado: valor total do pedido
SELECT p.id_pedido, c.nome, SUM(pp.quantidade * pp.preco_unitario) AS valor_total
FROM Pedido p
INNER JOIN Cliente c ON p.id_cliente = c.id_cliente
INNER JOIN PedidoProduto pp ON p.id_pedido = pp.id_pedido
GROUP BY p.id_pedido, c.nome
ORDER BY valor_total DESC;

-- Entregas com status específico e código de rastreio
SELECT e.id_entrega, e.status, e.codigo_rastreio, p.id_pedido
FROM Entrega e
INNER JOIN Pedido p ON e.id_pedido = p.id_pedido
WHERE e.status = 'Em trânsito';

-- Clientes PF e PJ (exclusividade)
SELECT c.id_cliente, c.nome,
       CASE WHEN pf.cpf IS NOT NULL THEN 'PF'
            WHEN pj.cnpj IS NOT NULL THEN 'PJ'
            ELSE 'Desconhecido' END AS tipo
FROM Cliente c
LEFT JOIN ClientePF pf ON c.id_cliente = pf.id_cliente
LEFT JOIN ClientePJ pj ON c.id_cliente = pj.id_cliente;

-- Clientes com mais de uma forma de pagamento
SELECT c.id_cliente, c.nome, COUNT(pag.id_pagamento) AS formas_pagamento
FROM Cliente c
INNER JOIN Pagamento pag ON c.id_cliente = pag.id_cliente
GROUP BY c.id_cliente, c.nome
HAVING COUNT(pag.id_pagamento) > 1;
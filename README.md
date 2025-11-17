# Projeto Lógico de Banco de Dados - E-commerce

## Descrição do Projeto Lógico

Este projeto apresenta a modelagem lógica de um banco de dados para um cenário de e-commerce, considerando os seguintes pontos:

- **Cliente PJ e PF**: Uma conta pode ser Pessoa Jurídica (PJ) ou Pessoa Física (PF), mas não pode ter as duas informações simultaneamente. A modelagem utiliza especialização/exclusão para garantir esta regra.
- **Pagamento**: Um cliente pode cadastrar mais de uma forma de pagamento.
- **Entrega**: Cada entrega possui status e código de rastreio.
- **Relacionamentos EER**: O modelo contempla relacionamentos complexos, como especialização, generalização e relacionamentos muitos-para-muitos.

### Principais Entidades e Relacionamentos

- **Cliente** (id_cliente, nome, email, tipo_cliente)
  - **ClientePF** (id_cliente, cpf, data_nascimento)
  - **ClientePJ** (id_cliente, cnpj, razao_social)
- **Produto** (id_produto, nome, descricao, preco, id_fornecedor)
- **Fornecedor** (id_fornecedor, nome, contato)
- **Vendedor** (id_vendedor, nome, contato)
- **Estoque** (id_estoque, id_produto, quantidade)
- **Pedido** (id_pedido, id_cliente, data_pedido, status)
- **Pagamento** (id_pagamento, id_cliente, tipo_pagamento, detalhes)
- **Entrega** (id_entrega, id_pedido, status, codigo_rastreio)
- **PedidoProduto** (id_pedido, id_produto, quantidade, preco_unitario)

### Regras e Constraints

- Chaves primárias e estrangeiras definidas conforme o relacionamento entre entidades.
- Constraints para garantir exclusividade entre ClientePF e ClientePJ.
- Relacionamentos muitos-para-muitos resolvidos por tabelas associativas (ex: PedidoProduto).
- Integridade referencial entre produtos, fornecedores, pedidos e clientes.

## Script SQL

O script SQL para criação do esquema do banco de dados está disponível no arquivo `schema.sql`. Ele inclui:

- Criação das tabelas com suas constraints.
- Definição de chaves primárias e estrangeiras.
- Implementação das regras de especialização/exclusão para ClientePF e ClientePJ.

## Inserção de Dados

O arquivo `data.sql` contém exemplos de inserção de dados para testes, incluindo clientes PF e PJ, produtos, fornecedores, pedidos, pagamentos e entregas.

## Geração automática de dados

O arquivo `generate_data.py` gera automaticamente milhares de comandos SQL para popular o banco de dados do projeto e-commerce.
Ele cria o arquivo `data.sql` com inserções para todas as tabelas principais do modelo lógico.

**Como executar:**
1. Certifique-se de ter o Python instalado.
2. Salve o arquivo como `generate_data.py` no diretório do projeto.
3. Execute no terminal/cmd:
   ```
   python generate_data.py
   ```
4. O arquivo `data.sql` será gerado no mesmo diretório, pronto para ser importado no banco de dados.

Não são necessárias bibliotecas externas.

## Exemplos de Queries SQL

O arquivo `queries.sql` apresenta exemplos de consultas SQL utilizando:

- Recuperações simples com `SELECT`
- Filtros com `WHERE`
- Expressões para atributos derivados
- Ordenação com `ORDER BY`
- Filtros em grupos com `HAVING`
- Junções entre tabelas para consultas complexas

### Exemplos de Perguntas Respondidas pelas Queries

- Quantos pedidos foram feitos por cada cliente?
- Algum vendedor também é fornecedor?
- Relação de produtos, fornecedores e estoques.
- Relação de nomes dos fornecedores e nomes dos produtos.

### Exemplos de Respostas com os Dados Gerados

- **Quantos pedidos foram feitos por cada cliente?**
  - Cada cliente possui 2 pedidos, totalizando 3.000 pedidos para 1.500 clientes PF e 1.000 pedidos para 500 clientes PJ (caso você gere pedidos para PJ também).
  - Exemplo: ClientePF1 fez 2 pedidos, ClientePF2 fez 2 pedidos, etc.

- **Algum vendedor também é fornecedor?**
  - Sim, pelo menos o nome "Fornecedor X" aparece tanto em Vendedor quanto em Fornecedor, conforme os dados iniciais e pode ser expandido nos dados gerados.

- **Relação de produtos, fornecedores e estoques**
  - Cada produto está associado a um fornecedor (id_fornecedor alternando entre 1, 2 e 3).
  - O estoque de cada produto varia de 1 a 100 unidades.
  - Exemplo: Produto1 pertence ao Fornecedor2 e tem 2 unidades em estoque.

- **Relação de nomes dos fornecedores e nomes dos produtos**
  - Para cada produto, é possível consultar o nome do fornecedor correspondente.
  - Exemplo: Produto10 está associado ao Fornecedor1, Produto11 ao Fornecedor2, etc.

## Diretrizes

- Não há um número mínimo de queries, mas todos os tópicos acima estão contemplados.
- As cláusulas podem aparecer em mais de uma query.
- O projeto está pronto para ser adicionado a um repositório do Github para avaliação.


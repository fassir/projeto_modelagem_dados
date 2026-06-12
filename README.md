<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1F9BD4,50:2E75B6,100:16265F&height=200&section=header&text=Modelagem%20de%20Dados%20—%20E-commerce&fontSize=40&fontColor=ffffff&fontAlignY=38&desc=Banco%20de%20Dados%20Relacional%20com%20Especialização%20PF%2FPJ&descAlignY=58&descSize=18" width="100%"/>

[![SQL](https://img.shields.io/badge/SQL-Modelagem%20de%20Dados-003B57?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.mysql.com/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)](https://www.mysql.com/)

[![SQL](https://img.shields.io/badge/SQL-003B57?style=flat-square&logo=postgresql&logoColor=white)](https://www.mysql.com/)
[![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org/)
[![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white)](https://www.mysql.com/)
[![ERD](https://img.shields.io/badge/ERD-Modelagem%20Lógica-orange?style=flat-square)](https://github.com/fassir)
[![Faker](https://img.shields.io/badge/Faker-Dados%20Sintéticos-9C27B0?style=flat-square)](https://faker.readthedocs.io/)

</div>

---

## 🎯 Sobre o Projeto

Modelagem lógica completa de banco de dados para um sistema de **e-commerce**, com foco em especialização de entidades (PF/PJ mutuamente exclusivos), relacionamentos muitos-para-muitos e constraints de integridade. O projeto percorre todas as etapas: modelagem → DDL → inserção de dados → consultas analíticas.

---

## 🗂️ Estrutura do Repositório

```
projeto_modelagem_dados/
├── schema.sql            # DDL — criação de todas as tabelas e constraints
├── data.sql              # DML — inserção de dados de exemplo
├── queries.sql           # Consultas analíticas e relatórios
├── generate_data.py      # Gerador de dados sintéticos com Faker
└── README.md
```

---

## 🧩 Diagrama Entidade-Relacionamento

```
                        ┌──────────────┐
                        │   Cliente    │
                        └──────┬───────┘
               ┌───────────────┼───────────────┐
               ▼               │               ▼
        ┌──────────┐   (especialização  ┌──────────┐
        │ClientePF │   mutuamente       │ClientePJ │
        │ CPF, Nome│   exclusiva)       │ CNPJ, IE │
        └──────────┘                   └──────────┘
               │
               ▼
          ┌─────────┐       ┌──────────────┐
          │ Pedido  │──────▶│PedidoProduto │◀──────┐
          └────┬────┘       └──────────────┘       │
               │                                   │
               ▼                              ┌────┴─────┐
          ┌──────────┐                        │ Produto  │
          │Pagamento │                        └────┬─────┘
          └──────────┘                             │
               │                        ┌──────────┴────────┐
               ▼                        ▼                   ▼
          ┌──────────┐          ┌──────────────┐    ┌─────────────┐
          │ Entrega  │          │  Fornecedor  │    │   Estoque   │
          └──────────┘          └──────────────┘    └─────────────┘
                                       │
                                       ▼
                                ┌──────────────┐
                                │   Vendedor   │
                                └──────────────┘
```

---

## 📐 Entidades e Atributos

<details>
<summary><strong>👤 Cliente (especialização PF/PJ)</strong></summary>

```sql
-- Entidade pai
CREATE TABLE Cliente (
    ClienteID   INT         PRIMARY KEY AUTO_INCREMENT,
    Email       VARCHAR(100) UNIQUE NOT NULL,
    Telefone    VARCHAR(20),
    Endereco    VARCHAR(200),
    Tipo        ENUM('PF', 'PJ') NOT NULL
);

-- Especialização: Pessoa Física
CREATE TABLE ClientePF (
    ClienteID   INT         PRIMARY KEY,
    CPF         CHAR(11)    UNIQUE NOT NULL,
    Nome        VARCHAR(100) NOT NULL,
    DataNasc    DATE,
    FOREIGN KEY (ClienteID) REFERENCES Cliente(ClienteID)
);

-- Especialização: Pessoa Jurídica
CREATE TABLE ClientePJ (
    ClienteID   INT         PRIMARY KEY,
    CNPJ        CHAR(14)    UNIQUE NOT NULL,
    RazaoSocial VARCHAR(150) NOT NULL,
    IE          VARCHAR(20),
    FOREIGN KEY (ClienteID) REFERENCES Cliente(ClienteID)
);
-- Constraint: um cliente NUNCA pode ter registro em ambas as tabelas
-- Garantido via trigger ou lógica de aplicação
```

</details>

<details>
<summary><strong>🛒 Pedido e PedidoProduto (N:N)</strong></summary>

```sql
CREATE TABLE Pedido (
    PedidoID    INT         PRIMARY KEY AUTO_INCREMENT,
    ClienteID   INT         NOT NULL,
    DataPedido  DATETIME    DEFAULT CURRENT_TIMESTAMP,
    Status      ENUM('pendente','aprovado','enviado','entregue','cancelado'),
    Total       DECIMAL(10,2),
    FOREIGN KEY (ClienteID) REFERENCES Cliente(ClienteID)
);

-- Tabela associativa (N:N)
CREATE TABLE PedidoProduto (
    PedidoID    INT         NOT NULL,
    ProdutoID   INT         NOT NULL,
    Quantidade  INT         NOT NULL CHECK (Quantidade > 0),
    PrecoUnit   DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (PedidoID, ProdutoID),
    FOREIGN KEY (PedidoID)  REFERENCES Pedido(PedidoID),
    FOREIGN KEY (ProdutoID) REFERENCES Produto(ProdutoID)
);
```

</details>

<details>
<summary><strong>💳 Pagamento e 🚚 Entrega</strong></summary>

```sql
CREATE TABLE Pagamento (
    PagamentoID INT         PRIMARY KEY AUTO_INCREMENT,
    PedidoID    INT         NOT NULL UNIQUE,
    Metodo      ENUM('cartao_credito','cartao_debito','pix','boleto'),
    Status      ENUM('pendente','aprovado','recusado','estornado'),
    DataPag     DATETIME,
    Valor       DECIMAL(10,2),
    FOREIGN KEY (PedidoID) REFERENCES Pedido(PedidoID)
);

CREATE TABLE Entrega (
    EntregaID   INT         PRIMARY KEY AUTO_INCREMENT,
    PedidoID    INT         NOT NULL UNIQUE,
    Transportadora VARCHAR(100),
    CodigoRastreio VARCHAR(50),
    Status      ENUM('aguardando','em_transito','entregue','devolvido'),
    DataEstimada DATE,
    DataReal    DATE,
    FOREIGN KEY (PedidoID) REFERENCES Pedido(PedidoID)
);
```

</details>

---

## 💡 Tecnologias

<div align="center">

[![My Skills](https://skillicons.dev/icons?i=mysql,python&theme=dark)](https://mysql.com/)

</div>

| Tecnologia | Versão | Uso |
|------------|--------|-----|
| MySQL | 8.0 | Banco de dados relacional |
| SQL (DDL/DML) | — | Schema e inserção de dados |
| Python | 3.10+ | Geração de dados sintéticos |
| Faker | 18+ | Dados realistas para testes |

---

## 🔍 Consultas Analíticas (queries.sql)

<details>
<summary><strong>📊 Exemplos de queries implementadas</strong></summary>

```sql
-- Clientes PF com mais pedidos
SELECT pf.Nome, COUNT(p.PedidoID) AS total_pedidos, SUM(p.Total) AS receita_total
FROM ClientePF pf
JOIN Cliente c ON c.ClienteID = pf.ClienteID
JOIN Pedido p ON p.ClienteID = c.ClienteID
GROUP BY pf.ClienteID
ORDER BY total_pedidos DESC
LIMIT 10;

-- Produtos mais vendidos
SELECT pr.Nome, SUM(pp.Quantidade) AS unidades_vendidas,
       SUM(pp.Quantidade * pp.PrecoUnit) AS receita
FROM Produto pr
JOIN PedidoProduto pp ON pp.ProdutoID = pr.ProdutoID
JOIN Pedido p ON p.PedidoID = pp.PedidoID
WHERE p.Status = 'entregue'
GROUP BY pr.ProdutoID
ORDER BY unidades_vendidas DESC;

-- Taxa de conversão de pagamentos por método
SELECT Metodo, 
       COUNT(*) AS total,
       SUM(Status = 'aprovado') AS aprovados,
       ROUND(100 * SUM(Status = 'aprovado') / COUNT(*), 1) AS taxa_aprovacao
FROM Pagamento
GROUP BY Metodo;
```

</details>

---

## 🤖 Gerador de Dados (generate_data.py)

<details>
<summary><strong>🐍 Como funciona o gerador</strong></summary>

```python
# Exemplo de uso
from faker import Faker
import random, mysql.connector

fake = Faker('pt_BR')

def gerar_cliente_pf():
    return {
        'email':    fake.unique.email(),
        'telefone': fake.phone_number(),
        'endereco': fake.address(),
        'tipo':     'PF',
        'cpf':      fake.unique.cpf(),
        'nome':     fake.name(),
        'data_nasc': fake.date_of_birth(minimum_age=18, maximum_age=80)
    }

# Execução: python generate_data.py --clientes 500 --pedidos 2000
```

</details>

---

## 🚀 Como Executar

```bash
# 1. Clone o repositório
git clone https://github.com/fassir/projeto_modelagem_dados.git
cd projeto_modelagem_dados

# 2. Execute o schema
mysql -u root -p < schema.sql

# 3. Insira dados de exemplo
mysql -u root -p ecommerce_db < data.sql

# 4. Ou gere dados sintéticos
pip install faker mysql-connector-python
python generate_data.py

# 5. Execute as queries analíticas
mysql -u root -p ecommerce_db < queries.sql
```

---

## 👤 Autor

<div align="center">

**Fabio Piassi**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/fabio-piassi)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/fassir)

</div>

---

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:16265F,50:2E75B6,100:1F9BD4&height=120&section=footer" width="100%"/>

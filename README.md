# 🛒 Sistema de Gerenciamento de Mercado

Um sistema de mercado desenvolvido em **Python**, com interface gráfica utilizando Tkinter. O projeto permite simular o processo de vendas, controlar produtos e estoques e gerenciar operações administrativas protegidas por senha.

## 🚀 Sobre o projeto

O objetivo deste projeto é desenvolver uma aplicação que simule o funcionamento de um caixa de supermercado, reunindo funcionalidades de vendas, gerenciamento de produtos, controle de estoque e administração em uma única interface.

O sistema foi desenvolvido com foco em organização, praticidade e aprendizado de desenvolvimento de software.

## ✨ Funcionalidades

### 🛍️ Sistema de vendas

- Catálogo de produtos.
- Pesquisa por nome ou código.
- Adição de produtos ao carrinho.
- Aumento e diminuição de quantidades.
- Remoção de produtos.
- Cálculo automático do subtotal e total.
- Aplicação de cupons de desconto.
- Finalização de compras.

### 💳 Formas de pagamento

- Dinheiro ou cheque.
- Cartão à vista com desconto de 5%.
- Cartão em 2 vezes sem juros.
- Cartão em 3 ou mais parcelas com juros de 20%.
- Cálculo automático de troco.
- Sugestão de notas e moedas para o troco.

### 📦 Controle de estoque

- Baixa automática do estoque após a venda.
- Consulta da quantidade disponível.
- Reposição de produtos.
- Correção manual do estoque.
- Cadastro de novos produtos.

### 🔐 Painel administrativo

O acesso às funções administrativas é protegido por senha.

Recursos disponíveis:

- Cadastro de produtos.
- Reposição de estoque.
- Correção de estoque.
- Alteração da senha administrativa.

**Segurança da senha:**

- Criação de senha no primeiro acesso.
- Mínimo de 6 caracteres.
- Armazenamento de hash com PBKDF2-HMAC-SHA256.
- Utilização de salt para proteger a senha armazenada.

### 🧾 Comprovante de compra

- Geração automática de comprovante.
- Informações dos produtos comprados.
- Quantidades e valores.
- Descontos aplicados.
- Forma de pagamento.
- Opção de salvar o comprovante em arquivo `.txt`.

### 🔞 Verificação de idade

- Verificação de CPF.
- Validação da data de nascimento.
- Bloqueio de vendas de bebidas alcoólicas para menores de 18 anos.

## 🛠️ Tecnologias utilizadas

- **Python** — Linguagem principal.
- **Tkinter** — Interface gráfica.
- **JSON** — Armazenamento de produtos e configurações administrativas.
- **Hashlib** — Proteção da senha administrativa.
- **HMAC** — Comparação segura de hashes.
- **Datetime** — Manipulação de datas e horários.
- **OS** — Gerenciamento de arquivos e diretórios.
- **Secrets** — Geração de salt aleatório.

## 📥 Como executar

### 1. Instale o Python

Baixe o Python pelo site oficial:

[https://www.python.org/downloads/](https://www.python.org/downloads/)

### 2. Baixe o projeto

Clone o repositório ou baixe os arquivos do projeto.

### 3. Execute o sistema

Abra o terminal na pasta do projeto e execute:

```bash
python mercado_com_admin.py
```

Não é necessário instalar bibliotecas externas para as funcionalidades apresentadas, pois o projeto utiliza módulos da biblioteca padrão do Python.

## 📁 Arquivos gerados

O sistema cria e utiliza arquivos JSON para armazenar informações:

| Arquivo         | Finalidade                                     |
| --------------- | ---------------------------------------------- |
| `produtos.json` | Produtos, preços e estoque                     |
| `admin.json`    | Configuração protegida da senha administrativa |

Os arquivos são criados automaticamente quando necessário.

**Importante:** mantenha esses arquivos na mesma pasta do programa para preservar os dados. Faça cópias de segurança regularmente.

## 🔒 Primeiro acesso administrativo

Ao abrir a área administrativa pela primeira vez, o sistema solicitará a criação de uma senha com pelo menos 6 caracteres.

Nos próximos acessos, será necessário informar a senha cadastrada.

## ⚠️ Observação

Este projeto é uma aplicação de gerenciamento e simulação de vendas. O comprovante gerado é identificado pelo próprio sistema como **cupom não fiscal**, não substituindo um documento fiscal oficial.

## 👨‍💻 Desenvolvedor

Projeto desenvolvido por **Luiz Felipe Caterinque Campos**.

Estudante de programação, com interesse em desenvolvimento de software, automação e criação de sistemas utilizando Python.

---

⭐ Se gostou do projeto, deixe uma estrela no repositório!



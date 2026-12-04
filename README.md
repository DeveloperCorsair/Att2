# Projeto MongoDB – Mercado Livre

Projeto desenvolvido como atividade acadêmica para praticar operações CRUD utilizando Python e MongoDB.

## Objetivo

Praticar a integração entre Python e MongoDB, desenvolvendo operações CRUD, manipulação de documentos, listas e relacionamentos entre coleções por meio de referências utilizando `ObjectId`.

## Tecnologias utilizadas

- Python
- MongoDB Atlas
- PyMongo
- Python-dotenv

## Funcionalidades

O sistema permite realizar operações de cadastro, consulta, atualização e exclusão (CRUD) nas seguintes coleções:

- **Usuário:** cadastro de usuários, informações pessoais e endereços.
- **Vendedor:** cadastro e gerenciamento de vendedores.
- **Produto:** cadastro e gerenciamento de produtos.
- **Compra:** registro e gerenciamento de compras.
- **Favoritos:** gerenciamento dos produtos favoritos de cada usuário.

Os favoritos são armazenados diretamente dentro dos documentos da coleção `usuario`, sem a criação de uma coleção independente.

## Estrutura do projeto

```text
projeto/
│
├── config/
│   └── database.py
│
├── colecoes/
│   ├── usuario.py
│   ├── vendedor.py
│   ├── produto.py
│   └── compra.py
│
├── .env
├── .gitignore
└── main.py
```

## Configuração

1. Clone o repositório:

```bash
git clone https://github.com/DeveloperCorsair/MongoDB_Python.git
```

2. Acesse a pasta do projeto:

```bash
cd MongoDB_Python
```

3. Instale as dependências:

```bash
pip install pymongo python-dotenv
```

4. Crie um arquivo `.env` na raiz do projeto e configure sua conexão com o MongoDB Atlas:

```env
CHAVE_DB=sua_string_de_conexao_com_mongodb
```

5. Execute o sistema:

```bash
python main.py
```

## Banco de dados

O projeto utiliza o MongoDB Atlas como banco de dados, com uma base chamada `mercado_livre`.

A conexão é centralizada no arquivo `config/database.py`, permitindo que todos os módulos utilizem a mesma conexão.

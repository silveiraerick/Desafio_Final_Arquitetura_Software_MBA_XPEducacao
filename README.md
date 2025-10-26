# API REST de Produtos - Desafio Final Bootcamp Arquiteto(a) de Software

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0.23-red.svg)](https://www.sqlalchemy.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 📋 Sobre o Projeto

API RESTful desenvolvida como solução para o **Desafio Final do Bootcamp Arquiteto(a) de Software** da XP Educação. O projeto implementa uma API completa para gerenciamento de produtos, seguindo o padrão arquitetural **MVC (Model-View-Controller)** e as melhores práticas de desenvolvimento de software.

## 🎯 Objetivos Alcançados

✅ Implementação de API REST com padrão MVC  
✅ CRUD completo de Produtos  
✅ Endpoints adicionais (contagem, busca por nome)  
✅ Persistência de dados com SQLite  
✅ Documentação arquitetural completa (C4 Model + UML)  
✅ Código Python funcional e testável  
✅ Separação clara de responsabilidades (camadas)  

## 🏗️ Arquitetura

O projeto foi desenvolvido seguindo o padrão **MVC** com camadas bem definidas:

- **Model:** Entidades de domínio (Produto)
- **View:** Representação JSON das respostas HTTP
- **Controller:** Endpoints REST que gerenciam as requisições
- **Service:** Lógica de negócio e validações
- **Repository:** Acesso aos dados (padrão Repository)
- **Database:** Gerenciamento de conexões (padrão Singleton)

### Diagramas Arquiteturais

O projeto inclui os seguintes diagramas:

- **C4 Model - Nível 1:** Diagrama de Contexto
- **C4 Model - Nível 2:** Diagrama de Container
- **C4 Model - Nível 3:** Diagrama de Componentes
- **UML:** Diagrama de Classes
- **UML:** Diagrama de Sequência (Criar Produto)

Todos os diagramas estão disponíveis na pasta `diagramas/`.

## 🚀 Tecnologias Utilizadas

- **Python 3.11** - Linguagem de programação
- **Flask** - Framework web
- **SQLAlchemy** - ORM para acesso a dados
- **SQLite** - Banco de dados relacional
- **Flask-CORS** - Suporte a CORS

## 📁 Estrutura do Projeto

```
/desafio_final
├── README.md                    # Este arquivo
├── DOCUMENTACAO.md              # Documentação técnica completa
├── requirements.txt             # Dependências Python
├── test_api.py                  # Script de testes
├── .gitignore                   # Arquivos ignorados pelo Git
├── diagramas/                   # Diagramas arquiteturais
│   ├── c4_nivel1_contexto.png
│   ├── c4_nivel2_container.png
│   ├── c4_nivel3_componentes.png
│   ├── uml_classes.png
│   └── uml_sequencia_criar.png
└── src/                         # Código-fonte
    ├── app.py                   # Aplicação principal
    ├── controllers/             # Camada Controller
    │   └── produto_controller.py
    ├── models/                  # Camada Model
    │   └── produto.py
    ├── repositories/            # Camada Repository
    │   └── produto_repository.py
    ├── services/                # Camada Service
    │   └── produto_service.py
    └── database/                # Gerenciamento de BD
        └── database.py
```

## 🔧 Instalação e Execução

### Pré-requisitos

- Python 3.10 ou superior
- pip (gerenciador de pacotes Python)

### Passos

1. **Clone ou baixe o projeto:**
   ```bash
   cd desafio_final
   ```

2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Execute a aplicação:**
   ```bash
   cd src
   python app.py
   ```

4. **Acesse a API:**
   - URL base: `http://localhost:5000`
   - Documentação: `http://localhost:5000/`

## 📡 Endpoints da API

### Informações da API
```
GET /
```
Retorna informações sobre a API, versão e endpoints disponíveis.

### Listar Todos os Produtos
```
GET /produtos
```
Retorna todos os produtos cadastrados.

### Buscar Produto por ID
```
GET /produtos/{id}
```
Retorna um produto específico pelo ID.

### Buscar Produtos por Nome
```
GET /produtos/nome/{nome}
```
Retorna produtos que correspondam ao nome (busca parcial).

### Contar Produtos
```
GET /produtos/contar
```
Retorna o número total de produtos cadastrados.

### Criar Produto
```
POST /produtos
Content-Type: application/json

{
  "nome": "Nome do Produto",
  "descricao": "Descrição do produto",
  "preco": 99.90,
  "estoque": 10
}
```
Cria um novo produto.

### Atualizar Produto
```
PUT /produtos/{id}
Content-Type: application/json

{
  "nome": "Nome Atualizado",
  "descricao": "Nova descrição",
  "preco": 89.90,
  "estoque": 15
}
```
Atualiza um produto existente.

### Deletar Produto
```
DELETE /produtos/{id}
```
Remove um produto do sistema.

## 🧪 Testes

Execute o script de testes para validar todos os endpoints:

```bash
python test_api.py
```

O script irá:
1. Testar a rota raiz
2. Criar produtos de teste
3. Listar todos os produtos
4. Buscar por ID
5. Buscar por nome
6. Contar produtos
7. Atualizar produto
8. Deletar produto
9. Verificar lista final
# Desafio_Final_Arquitetura_Software_MBA_XPEducacao

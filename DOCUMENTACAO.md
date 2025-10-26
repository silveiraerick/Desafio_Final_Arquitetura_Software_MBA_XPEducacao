# Documentação da API REST de Produtos - Desafio Final

## 1. Introdução

Este documento detalha a arquitetura, estrutura e implementação da API REST de Produtos, desenvolvida como solução para o Desafio Final do Bootcamp Arquiteto(a) de Software. O objetivo foi projetar, documentar e implementar uma API RESTful seguindo o padrão arquitetural MVC (Model-View-Controller) para expor um CRUD completo de um domínio de negócio.

### 1.1. Domínio de Negócio

O domínio escolhido foi o de **Gerenciamento de Produtos**, comum em sistemas de e-commerce e vendas online. A API permite que parceiros e aplicações externas gerenciem o catálogo de produtos de forma programática.

### 1.2. Requisitos Funcionais

A API implementa as seguintes funcionalidades:

- **CRUD Completo:**
  - **Create:** Criar um novo produto.
  - **Read:** Ler um ou todos os produtos.
  - **Update:** Atualizar um produto existente.
  - **Delete:** Excluir um produto.
- **Endpoints Adicionais:**
  - **Contagem:** Retornar o número total de produtos.
  - **Busca por Nome:** Retornar produtos que correspondam a um nome específico.

### 1.3. Tecnologias Utilizadas

| Categoria   | Tecnologia     | Descrição                                         |
|-------------|----------------|---------------------------------------------------|
| Linguagem   | Python 3.11    | Linguagem de programação principal.               |
| Framework   | Flask          | Micro-framework web para a construção da API.     |
| ORM         | SQLAlchemy     | Mapeamento objeto-relacional para acesso a dados. |
| Banco de Dados | SQLite      | Banco de dados relacional embarcado.              |
| Diagramas   | Mermaid        | Ferramenta para geração de diagramas a partir de texto. |

---

## 2. Desenho Arquitetural

A arquitetura da solução foi modelada utilizando o **C4 Model** para uma visão em múltiplos níveis de abstração e **diagramas UML** para detalhar a estrutura e o comportamento do sistema.

### 2.1. C4 Model - Nível 1: Diagrama de Contexto

O diagrama de contexto mostra a API REST como um sistema central, interagindo com usuários, aplicações parceiras e o banco de dados.

![Diagrama de Contexto C4](diagramas/c4_nivel1_contexto.png)

### 2.2. C4 Model - Nível 2: Diagrama de Container

Este diagrama decompõe a API em seus principais containers lógicos, ilustrando a estrutura MVC e a interação entre as camadas.

![Diagrama de Container C4](diagramas/c4_nivel2_container.png)

### 2.3. C4 Model - Nível 3: Diagrama de Componentes

O diagrama de componentes detalha as responsabilidades de cada classe dentro das camadas Controller, Service, Model e Repository.

![Diagrama de Componentes C4](diagramas/c4_nivel3_componentes.png)

### 2.4. UML - Diagrama de Classes

O diagrama de classes UML descreve a estrutura estática do sistema, mostrando as classes, seus atributos, métodos e os relacionamentos entre elas.

![Diagrama de Classes UML](diagramas/uml_classes.png)

### 2.5. UML - Diagrama de Sequência (Criar Produto)

Este diagrama ilustra a sequência de interações entre os componentes para realizar a operação de criação de um novo produto.

![Diagrama de Sequência UML](diagramas/uml_sequencia_criar.png)

---

## 3. Estrutura de Pastas e Componentes

O projeto foi organizado seguindo as melhores práticas para aplicações Flask, separando as responsabilidades em pacotes distintos, de acordo com o padrão MVC.

```
/desafio_final
├── .gitignore
├── DOCUMENTACAO.md
├── requirements.txt
├── test_api.py
├── diagramas/
│   ├── c4_nivel1_contexto.mmd
│   ├── c4_nivel1_contexto.png
│   ├── ... (outros diagramas)
└── src/
    ├── __init__.py
    ├── app.py
    ├── controllers/
    │   ├── __init__.py
    │   └── produto_controller.py
    ├── models/
    │   ├── __init__.py
    │   └── produto.py
    ├── repositories/
    │   ├── __init__.py
    │   └── produto_repository.py
    ├── services/
    │   ├── __init__.py
    │   └── produto_service.py
    └── database/
        ├── __init__.py
        └── database.py
```

### 3.1. Descrição dos Componentes

| Componente                | Responsabilidade                                                                                                |
|---------------------------|-----------------------------------------------------------------------------------------------------------------|
| `app.py`                  | Ponto de entrada da aplicação. Cria a instância do Flask, inicializa o banco de dados e registra as rotas (Blueprints). |
| `database/database.py`    | Gerencia a conexão com o banco de dados (SQLite) utilizando SQLAlchemy. Implementa o padrão Singleton para garantir uma única instância. |
| `models/produto.py`       | **(Model)** Define a entidade de domínio `Produto` com seus atributos e métodos. Representa a tabela `produtos` no banco de dados. |
| `repositories/produto_repository.py` | **(Data Access Layer)** Implementa o padrão Repository. Isola a lógica de acesso a dados, realizando as operações de CRUD no banco de dados. |
| `services/produto_service.py` | **(Service Layer)** Contém a lógica de negócio da aplicação. Orquestra as operações, valida os dados e utiliza o repositório para interagir com o banco. |
| `controllers/produto_controller.py` | **(Controller/View)** Define os endpoints da API REST. Recebe as requisições HTTP, chama os serviços correspondentes e retorna as respostas em formato JSON. |
| `test_api.py`             | Script para testar todos os endpoints da API, garantindo o funcionamento correto de cada funcionalidade. |
| `DOCUMENTACAO.md`         | Este documento, contendo toda a explicação da arquitetura e implementação. |
| `diagramas/`              | Contém os arquivos-fonte (.mmd) e as imagens (.png) dos diagramas C4 e UML. |

---

## 4. Guia de Instalação e Execução

### 4.1. Pré-requisitos

- Python 3.10+
- pip (gerenciador de pacotes)

### 4.2. Instalação

1. Clone o repositório (ou descompacte os arquivos do projeto).
2. Navegue até a pasta raiz do projeto (`/desafio_final`).
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

### 4.3. Execução da API

1. Navegue até a pasta `src`:
   ```bash
   cd src
   ```
2. Execute a aplicação:
   ```bash
   python app.py
   ```
3. A API estará disponível em `http://localhost:5000`.

### 4.4. Testando a API

Com a API em execução, execute o script de teste em outro terminal:

1. Navegue até a pasta raiz do projeto (`/desafio_final`).
2. Execute o script de teste:
   ```bash
   python test_api.py
   ```

---
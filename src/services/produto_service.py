"""
Módulo Service - Produto
Contém a lógica de negócio para operações com Produto
"""
from typing import List, Optional, Dict
from models.produto import Produto
from repositories.produto_repository import ProdutoRepository


class ProdutoService:
    """
    Classe responsável pela lógica de negócio de Produto
    Implementa validações e regras de negócio
    """
    
    def __init__(self, produto_repository: ProdutoRepository):
        """
        Inicializa o serviço com um repositório
        
        Args:
            produto_repository (ProdutoRepository): Repositório de produtos
        """
        self.produto_repository = produto_repository
    
    def validar_dados(self, dados: Dict) -> tuple[bool, Optional[str]]:
        """
        Valida os dados de um produto
        
        Args:
            dados (Dict): Dicionário com os dados do produto
            
        Returns:
            tuple[bool, Optional[str]]: (válido, mensagem_erro)
        """
        # Validação de nome
        if not dados.get('nome') or len(dados.get('nome', '').strip()) == 0:
            return False, "Nome do produto é obrigatório"
        
        if len(dados.get('nome', '')) > 100:
            return False, "Nome do produto deve ter no máximo 100 caracteres"
        
        # Validação de descrição
        if dados.get('descricao') and len(dados.get('descricao', '')) > 500:
            return False, "Descrição deve ter no máximo 500 caracteres"
        
        # Validação de preço
        if not dados.get('preco'):
            return False, "Preço do produto é obrigatório"
        
        try:
            preco = float(dados.get('preco'))
            if preco <= 0:
                return False, "Preço deve ser maior que zero"
        except (ValueError, TypeError):
            return False, "Preço inválido"
        
        # Validação de estoque
        if dados.get('estoque') is not None:
            try:
                estoque = int(dados.get('estoque'))
                if estoque < 0:
                    return False, "Estoque não pode ser negativo"
            except (ValueError, TypeError):
                return False, "Estoque inválido"
        
        return True, None
    
    def criar_produto(self, dados: Dict) -> Produto:
        """
        Cria um novo produto
        
        Args:
            dados (Dict): Dados do produto
            
        Returns:
            Produto: Produto criado
            
        Raises:
            ValueError: Se os dados forem inválidos
        """
        valido, erro = self.validar_dados(dados)
        if not valido:
            raise ValueError(erro)
        
        produto = Produto.from_dict(dados)
        return self.produto_repository.save(produto)
    
    def buscar_todos(self) -> List[Produto]:
        """
        Busca todos os produtos
        
        Returns:
            List[Produto]: Lista de todos os produtos
        """
        return self.produto_repository.find_all()
    
    def buscar_por_id(self, produto_id: int) -> Optional[Produto]:
        """
        Busca um produto por ID
        
        Args:
            produto_id (int): ID do produto
            
        Returns:
            Optional[Produto]: Produto encontrado ou None
        """
        return self.produto_repository.find_by_id(produto_id)
    
    def buscar_por_nome(self, nome: str) -> List[Produto]:
        """
        Busca produtos por nome
        
        Args:
            nome (str): Nome ou parte do nome
            
        Returns:
            List[Produto]: Lista de produtos encontrados
        """
        if not nome or len(nome.strip()) == 0:
            return []
        return self.produto_repository.find_by_name(nome)
    
    def atualizar_produto(self, produto_id: int, dados: Dict) -> Optional[Produto]:
        """
        Atualiza um produto existente
        
        Args:
            produto_id (int): ID do produto
            dados (Dict): Novos dados do produto
            
        Returns:
            Optional[Produto]: Produto atualizado ou None se não encontrado
            
        Raises:
            ValueError: Se os dados forem inválidos
        """
        produto = self.produto_repository.find_by_id(produto_id)
        if not produto:
            return None
        
        valido, erro = self.validar_dados(dados)
        if not valido:
            raise ValueError(erro)
        
        # Atualiza os campos
        produto.nome = dados.get('nome')
        produto.descricao = dados.get('descricao')
        produto.preco = float(dados.get('preco'))
        produto.estoque = int(dados.get('estoque', 0))
        
        return self.produto_repository.update(produto)
    
    def deletar_produto(self, produto_id: int) -> bool:
        """
        Deleta um produto
        
        Args:
            produto_id (int): ID do produto
            
        Returns:
            bool: True se deletado, False se não encontrado
        """
        return self.produto_repository.delete(produto_id)
    
    def contar_produtos(self) -> int:
        """
        Conta o total de produtos
        
        Returns:
            int: Número total de produtos
        """
        return self.produto_repository.count()


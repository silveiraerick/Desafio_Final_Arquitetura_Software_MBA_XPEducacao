"""
Módulo Repository - Produto
Responsável pelo acesso aos dados de Produto
"""
from typing import List, Optional
from sqlalchemy.orm import Session
from models.produto import Produto


class ProdutoRepository:
    """
    Classe responsável pelas operações de acesso a dados de Produto
    Implementa o padrão Repository
    """
    
    def __init__(self, session: Session):
        """
        Inicializa o repositório com uma sessão do banco de dados
        
        Args:
            session (Session): Sessão do SQLAlchemy
        """
        self.session = session
    
    def save(self, produto: Produto) -> Produto:
        """
        Salva um novo produto no banco de dados
        
        Args:
            produto (Produto): Instância do produto a ser salvo
            
        Returns:
            Produto: Produto salvo com ID gerado
        """
        try:
            self.session.add(produto)
            self.session.commit()
            self.session.refresh(produto)
            return produto
        except Exception as e:
            self.session.rollback()
            raise Exception(f"Erro ao salvar produto: {str(e)}")
    
    def find_all(self) -> List[Produto]:
        """
        Busca todos os produtos
        
        Returns:
            List[Produto]: Lista com todos os produtos
        """
        return self.session.query(Produto).all()
    
    def find_by_id(self, produto_id: int) -> Optional[Produto]:
        """
        Busca um produto por ID
        
        Args:
            produto_id (int): ID do produto
            
        Returns:
            Optional[Produto]: Produto encontrado ou None
        """
        return self.session.query(Produto).filter(Produto.id == produto_id).first()
    
    def find_by_name(self, nome: str) -> List[Produto]:
        """
        Busca produtos por nome (busca parcial, case-insensitive)
        
        Args:
            nome (str): Nome ou parte do nome do produto
            
        Returns:
            List[Produto]: Lista de produtos que correspondem ao nome
        """
        return self.session.query(Produto).filter(
            Produto.nome.ilike(f'%{nome}%')
        ).all()
    
    def update(self, produto: Produto) -> Produto:
        """
        Atualiza um produto existente
        
        Args:
            produto (Produto): Produto com dados atualizados
            
        Returns:
            Produto: Produto atualizado
        """
        try:
            self.session.merge(produto)
            self.session.commit()
            return produto
        except Exception as e:
            self.session.rollback()
            raise Exception(f"Erro ao atualizar produto: {str(e)}")
    
    def delete(self, produto_id: int) -> bool:
        """
        Deleta um produto por ID
        
        Args:
            produto_id (int): ID do produto a ser deletado
            
        Returns:
            bool: True se deletado com sucesso, False caso contrário
        """
        try:
            produto = self.find_by_id(produto_id)
            if produto:
                self.session.delete(produto)
                self.session.commit()
                return True
            return False
        except Exception as e:
            self.session.rollback()
            raise Exception(f"Erro ao deletar produto: {str(e)}")
    
    def count(self) -> int:
        """
        Conta o número total de produtos
        
        Returns:
            int: Número total de produtos
        """
        return self.session.query(Produto).count()


"""
Módulo de Model - Produto
Define a entidade de domínio Produto
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class Produto(Base):
    """
    Classe que representa a entidade Produto no domínio
    
    Attributes:
        id (int): Identificador único do produto
        nome (str): Nome do produto
        descricao (str): Descrição detalhada do produto
        preco (float): Preço do produto
        estoque (int): Quantidade em estoque
        created_at (datetime): Data e hora de criação do registro
    """
    __tablename__ = 'produtos'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    descricao = Column(String(500))
    preco = Column(Float, nullable=False)
    estoque = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """
        Converte a entidade para um dicionário
        
        Returns:
            dict: Representação do produto em formato de dicionário
        """
        return {
            'id': self.id,
            'nome': self.nome,
            'descricao': self.descricao,
            'preco': self.preco,
            'estoque': self.estoque,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    @staticmethod
    def from_dict(dados):
        """
        Cria uma instância de Produto a partir de um dicionário
        
        Args:
            dados (dict): Dicionário com os dados do produto
            
        Returns:
            Produto: Instância da entidade Produto
        """
        return Produto(
            nome=dados.get('nome'),
            descricao=dados.get('descricao'),
            preco=dados.get('preco'),
            estoque=dados.get('estoque', 0)
        )
    
    def __repr__(self):
        return f"<Produto(id={self.id}, nome='{self.nome}', preco={self.preco})>"


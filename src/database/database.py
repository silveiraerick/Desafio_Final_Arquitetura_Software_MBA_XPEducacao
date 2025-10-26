"""
Módulo Database
Gerencia a conexão com o banco de dados SQLite
Implementa o padrão Singleton
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from models import Base


class Database:
    """
    Classe Singleton para gerenciar a conexão com o banco de dados
    """
    _instance = None
    _engine = None
    _session_factory = None
    
    def __new__(cls):
        """
        Implementa o padrão Singleton
        """
        if cls._instance is None:
            cls._instance = super(Database, cls).__new__(cls)
        return cls._instance
    
    def __init__(self):
        """
        Inicializa a conexão com o banco de dados
        """
        if self._engine is None:
            # Cria o engine do SQLAlchemy
            self._engine = create_engine(
                'sqlite:///produtos.db',
                echo=False,  # Mude para True para ver as queries SQL
                connect_args={'check_same_thread': False}
            )
            
            # Cria a session factory
            self._session_factory = scoped_session(
                sessionmaker(bind=self._engine)
            )
    
    def get_session(self):
        """
        Retorna uma sessão do banco de dados
        
        Returns:
            Session: Sessão do SQLAlchemy
        """
        return self._session_factory()
    
    def init_db(self):
        """
        Inicializa o banco de dados criando todas as tabelas
        """
        Base.metadata.create_all(self._engine)
        print("✅ Banco de dados inicializado com sucesso!")
    
    def close_session(self):
        """
        Fecha a sessão atual
        """
        self._session_factory.remove()


# Instância global do banco de dados
db = Database()


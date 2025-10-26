"""
Pacote Controllers
Contém os controladores REST da aplicação
"""
from .produto_controller import produto_bp, init_controller

__all__ = ['produto_bp', 'init_controller']


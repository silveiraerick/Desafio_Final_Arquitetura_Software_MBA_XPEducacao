"""
Módulo Controller - Produto
Define os endpoints REST da API
"""
from flask import Blueprint, request, jsonify
from services.produto_service import ProdutoService
from repositories.produto_repository import ProdutoRepository
from database import db

# Cria o Blueprint para os endpoints de produtos
produto_bp = Blueprint('produtos', __name__, url_prefix='/produtos')

# Inicializa o service (será injetado pela aplicação principal)
produto_service = None


def init_controller():
    """
    Inicializa o controller com as dependências necessárias
    """
    global produto_service
    session = db.get_session()
    produto_repository = ProdutoRepository(session)
    produto_service = ProdutoService(produto_repository)


@produto_bp.route('', methods=['GET'])
def listar_todos():
    """
    GET /produtos
    Retorna todos os produtos
    
    Returns:
        JSON: Lista de produtos
    """
    try:
        produtos = produto_service.buscar_todos()
        return jsonify({
            'success': True,
            'data': [p.to_dict() for p in produtos],
            'total': len(produtos)
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@produto_bp.route('/<int:produto_id>', methods=['GET'])
def buscar_por_id(produto_id):
    """
    GET /produtos/{id}
    Retorna um produto específico por ID
    
    Args:
        produto_id (int): ID do produto
        
    Returns:
        JSON: Produto encontrado ou erro 404
    """
    try:
        produto = produto_service.buscar_por_id(produto_id)
        if produto:
            return jsonify({
                'success': True,
                'data': produto.to_dict()
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Produto não encontrado'
            }), 404
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@produto_bp.route('/nome/<string:nome>', methods=['GET'])
def buscar_por_nome(nome):
    """
    GET /produtos/nome/{nome}
    Busca produtos por nome (busca parcial)
    
    Args:
        nome (str): Nome ou parte do nome do produto
        
    Returns:
        JSON: Lista de produtos encontrados
    """
    try:
        produtos = produto_service.buscar_por_nome(nome)
        return jsonify({
            'success': True,
            'data': [p.to_dict() for p in produtos],
            'total': len(produtos)
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@produto_bp.route('/contar', methods=['GET'])
def contar():
    """
    GET /produtos/contar
    Retorna o número total de produtos
    
    Returns:
        JSON: Total de produtos
    """
    try:
        total = produto_service.contar_produtos()
        return jsonify({
            'success': True,
            'total': total
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@produto_bp.route('', methods=['POST'])
def criar():
    """
    POST /produtos
    Cria um novo produto
    
    Body (JSON):
        {
            "nome": "string",
            "descricao": "string",
            "preco": float,
            "estoque": int
        }
        
    Returns:
        JSON: Produto criado
    """
    try:
        dados = request.get_json()
        
        if not dados:
            return jsonify({
                'success': False,
                'error': 'Dados não fornecidos'
            }), 400
        
        produto = produto_service.criar_produto(dados)
        return jsonify({
            'success': True,
            'data': produto.to_dict(),
            'message': 'Produto criado com sucesso'
        }), 201
        
    except ValueError as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@produto_bp.route('/<int:produto_id>', methods=['PUT'])
def atualizar(produto_id):
    """
    PUT /produtos/{id}
    Atualiza um produto existente
    
    Args:
        produto_id (int): ID do produto
        
    Body (JSON):
        {
            "nome": "string",
            "descricao": "string",
            "preco": float,
            "estoque": int
        }
        
    Returns:
        JSON: Produto atualizado
    """
    try:
        dados = request.get_json()
        
        if not dados:
            return jsonify({
                'success': False,
                'error': 'Dados não fornecidos'
            }), 400
        
        produto = produto_service.atualizar_produto(produto_id, dados)
        
        if produto:
            return jsonify({
                'success': True,
                'data': produto.to_dict(),
                'message': 'Produto atualizado com sucesso'
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Produto não encontrado'
            }), 404
            
    except ValueError as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@produto_bp.route('/<int:produto_id>', methods=['DELETE'])
def deletar(produto_id):
    """
    DELETE /produtos/{id}
    Deleta um produto
    
    Args:
        produto_id (int): ID do produto
        
    Returns:
        JSON: Confirmação de deleção
    """
    try:
        deletado = produto_service.deletar_produto(produto_id)
        
        if deletado:
            return jsonify({
                'success': True,
                'message': 'Produto deletado com sucesso'
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Produto não encontrado'
            }), 404
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


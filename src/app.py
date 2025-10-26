"""
Aplicação Principal - API REST de Produtos
Implementa o padrão arquitetural MVC
"""
from flask import Flask, jsonify
from flask_cors import CORS
from database import db
from controllers import produto_bp, init_controller


def create_app():
    """
    Factory function para criar a aplicação Flask
    
    Returns:
        Flask: Instância da aplicação configurada
    """
    app = Flask(__name__)
    
    # Configurações da aplicação
    app.config['JSON_SORT_KEYS'] = False
    app.config['JSONIFY_PRETTYPRINT_REGULAR'] = True
    
    # Habilita CORS para permitir requisições de diferentes origens
    CORS(app)
    
    # Inicializa o banco de dados
    db.init_db()
    
    # Inicializa os controllers
    init_controller()
    
    # Registra os blueprints (rotas)
    app.register_blueprint(produto_bp)
    
    # Rota raiz - informações da API
    @app.route('/', methods=['GET'])
    def index():
        return jsonify({
            'api': 'API REST de Produtos',
            'versao': '1.0.0',
            'descricao': 'API RESTful seguindo o padrão MVC para gerenciamento de produtos',
            'endpoints': {
                'listar_todos': 'GET /produtos',
                'buscar_por_id': 'GET /produtos/{id}',
                'buscar_por_nome': 'GET /produtos/nome/{nome}',
                'contar': 'GET /produtos/contar',
                'criar': 'POST /produtos',
                'atualizar': 'PUT /produtos/{id}',
                'deletar': 'DELETE /produtos/{id}'
            },
            'arquitetura': 'MVC (Model-View-Controller)',
            'tecnologias': {
                'framework': 'Flask',
                'orm': 'SQLAlchemy',
                'database': 'SQLite',
                'linguagem': 'Python 3.11'
            }
        }), 200
    
    # Handler de erro 404
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            'success': False,
            'error': 'Endpoint não encontrado'
        }), 404
    
    # Handler de erro 500
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({
            'success': False,
            'error': 'Erro interno do servidor'
        }), 500
    
    return app


if __name__ == '__main__':
    app = create_app()
    print("=" * 60)
    print("🚀 API REST de Produtos - Padrão MVC")
    print("=" * 60)
    print("📍 Servidor rodando em: http://localhost:5000")
    print("📚 Documentação: http://localhost:5000/")
    print("=" * 60)
    app.run(host='0.0.0.0', port=5000, debug=True)


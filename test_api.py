"""
Script de Teste da API REST de Produtos
Testa todos os endpoints disponíveis
"""
import requests
import json

BASE_URL = "http://localhost:5000"


def print_response(title, response):
    """Imprime a resposta de forma formatada"""
    print("\n" + "=" * 60)
    print(f"📌 {title}")
    print("=" * 60)
    print(f"Status Code: {response.status_code}")
    print(f"Response:")
    print(json.dumps(response.json(), indent=2, ensure_ascii=False))


def test_api():
    """Executa todos os testes da API"""
    
    print("\n🧪 Iniciando testes da API REST de Produtos")
    print("=" * 60)
    
    # 1. Teste da rota raiz
    print("\n1️⃣ Testando rota raiz (GET /)")
    response = requests.get(f"{BASE_URL}/")
    print_response("Informações da API", response)
    
    # 2. Criar produtos
    print("\n2️⃣ Criando produtos (POST /produtos)")
    
    produtos_teste = [
        {
            "nome": "Notebook Dell",
            "descricao": "Notebook Dell Inspiron 15, Intel i7, 16GB RAM, 512GB SSD",
            "preco": 4500.00,
            "estoque": 10
        },
        {
            "nome": "Mouse Logitech",
            "descricao": "Mouse sem fio Logitech MX Master 3",
            "preco": 350.00,
            "estoque": 25
        },
        {
            "nome": "Teclado Mecânico",
            "descricao": "Teclado mecânico RGB, switches blue",
            "preco": 450.00,
            "estoque": 15
        }
    ]
    
    produtos_criados = []
    for produto in produtos_teste:
        response = requests.post(f"{BASE_URL}/produtos", json=produto)
        print_response(f"Criar produto: {produto['nome']}", response)
        if response.status_code == 201:
            produtos_criados.append(response.json()['data'])
    
    # 3. Listar todos os produtos
    print("\n3️⃣ Listando todos os produtos (GET /produtos)")
    response = requests.get(f"{BASE_URL}/produtos")
    print_response("Lista de todos os produtos", response)
    
    # 4. Buscar por ID
    if produtos_criados:
        produto_id = produtos_criados[0]['id']
        print(f"\n4️⃣ Buscando produto por ID (GET /produtos/{produto_id})")
        response = requests.get(f"{BASE_URL}/produtos/{produto_id}")
        print_response(f"Buscar produto ID {produto_id}", response)
    
    # 5. Buscar por nome
    print("\n5️⃣ Buscando por nome (GET /produtos/nome/Mouse)")
    response = requests.get(f"{BASE_URL}/produtos/nome/Mouse")
    print_response("Buscar por nome 'Mouse'", response)
    
    # 6. Contar produtos
    print("\n6️⃣ Contando produtos (GET /produtos/contar)")
    response = requests.get(f"{BASE_URL}/produtos/contar")
    print_response("Contar produtos", response)
    
    # 7. Atualizar produto
    if produtos_criados:
        produto_id = produtos_criados[0]['id']
        print(f"\n7️⃣ Atualizando produto (PUT /produtos/{produto_id})")
        dados_atualizacao = {
            "nome": "Notebook Dell Atualizado",
            "descricao": "Notebook Dell Inspiron 15 - PROMOÇÃO",
            "preco": 4200.00,
            "estoque": 8
        }
        response = requests.put(f"{BASE_URL}/produtos/{produto_id}", json=dados_atualizacao)
        print_response(f"Atualizar produto ID {produto_id}", response)
    
    # 8. Deletar produto
    if len(produtos_criados) > 1:
        produto_id = produtos_criados[-1]['id']
        print(f"\n8️⃣ Deletando produto (DELETE /produtos/{produto_id})")
        response = requests.delete(f"{BASE_URL}/produtos/{produto_id}")
        print_response(f"Deletar produto ID {produto_id}", response)
    
    # 9. Verificar lista final
    print("\n9️⃣ Verificando lista final de produtos (GET /produtos)")
    response = requests.get(f"{BASE_URL}/produtos")
    print_response("Lista final de produtos", response)
    
    print("\n" + "=" * 60)
    print("✅ Testes concluídos!")
    print("=" * 60)


if __name__ == "__main__":
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("\n❌ Erro: Não foi possível conectar à API.")
        print("Certifique-se de que o servidor está rodando em http://localhost:5000")
    except Exception as e:
        print(f"\n❌ Erro durante os testes: {str(e)}")


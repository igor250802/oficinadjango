from django.shortcuts import render
from .models import Produto  # Importa o modelo de Produto para buscar no banco

# 1. View da Página Inicial (Home)
def home(request):
    """
    Esta função apenas renderiza a página de boas-vindas da loja.
    """
    return render(request, 'app/home.html')

# 2. View da Vitrine (Lista de Produtos)
def listar_produtos(request):
    """
    Esta função busca todos os produtos cadastrados no PostgreSQL
    e os envia para o template HTML.
    """
    # Produto.objects.all() é o equivalente ao "SELECT * FROM app_produto"
    produtos = Produto.objects.all() 
    
    # O dicionário {'produtos': produtos} permite usar os dados dentro do HTML
    return render(request, 'app/lista.html', {'produtos': produtos})
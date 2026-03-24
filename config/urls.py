from django.contrib import admin
from django.urls import path
# Importamos as duas funções que estão no seu views.py
from app.views import listar_produtos, home 

urlpatterns = [
    # Rota do Painel Administrativo
    path('admin/', admin.site.urls),
    
    # Rota da Página Inicial (http://127.0.0.1:8000/)
    # O primeiro argumento vazio '' significa que esta é a página de entrada.
    path('', home, name='home'), 
    
    # Rota da Vitrine (http://127.0.0.1:8000/produtos/)
    path('produtos/', listar_produtos, name='listar_produtos'),
]
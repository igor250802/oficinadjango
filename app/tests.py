from django.test import TestCase
from django.urls import reverse

class PaginaProdutosTest(TestCase):
    def test_acesso_vitrine(self):
        """Verifica se a URL de produtos responde com sucesso"""
        response = self.client.get(reverse('listar_produtos'))
        self.assertEqual(response.status_code, 200)

    def test_acesso_home(self):
        """Verifica se a Home responde com sucesso"""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
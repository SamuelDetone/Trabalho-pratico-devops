import unittest
from app import pegar_cotacao

class TestApp(unittest.TestCase):
    def test_cotacao_valida(self):
        # Teste básico: PETR4 deve retornar um valor
        self.assertIsNotNone(pegar_cotacao("PETR4"))

    def test_cotacao_invalida(self):
        # Teste de erro: Um ticker inexistente deve retornar None
        self.assertIsNone(pegar_cotacao("ABCD4"))

if __name__ == "__main__":
    unittest.main()
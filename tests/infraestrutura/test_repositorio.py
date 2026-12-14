import unittest
from decimal import Decimal

from financeiro.dominio.modelos import Transacao
from financeiro.infraestrutura.repositorio import RepositorioTransacoesEmMemoria


class TestRepositorioTransacoesEmMemoria(unittest.TestCase):
    def test_adiciona_busca_lista_atualiza_e_exclui(self):
        repositorio = RepositorioTransacoesEmMemoria()
        transacao = Transacao(
            1, "despesa", Decimal("80.00"), "Internet", "Moradia"
        )

        repositorio.adicionar(transacao)
        self.assertEqual(repositorio.buscar(1), transacao)
        self.assertEqual(repositorio.listar(), (transacao,))

        atualizada = Transacao(
            1, "despesa", Decimal("90.00"), "Internet", "Moradia"
        )
        repositorio.atualizar(atualizada)
        self.assertEqual(repositorio.buscar(1), atualizada)
        self.assertTrue(repositorio.excluir(1))
        self.assertFalse(repositorio.excluir(1))
        self.assertIsNone(repositorio.buscar(1))

    def test_atualizar_id_inexistente_gera_erro(self):
        repositorio = RepositorioTransacoesEmMemoria()
        transacao = Transacao(
            1, "despesa", Decimal("80.00"), "Internet", "Moradia"
        )

        with self.assertRaises(KeyError):
            repositorio.atualizar(transacao)


if __name__ == "__main__":
    unittest.main()

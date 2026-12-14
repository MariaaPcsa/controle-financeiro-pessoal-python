import unittest
from decimal import Decimal

from financeiro.infraestrutura.repositorio import RepositorioTransacoesEmMemoria
from financeiro.dominio.servico import GerenciadorTransacoes


class TestGerenciadorTransacoes(unittest.TestCase):
    def setUp(self):
        self.servico = GerenciadorTransacoes(RepositorioTransacoesEmMemoria())

    def test_cadastra_edita_lista_e_exclui_transacao(self):
        transacao = self.servico.adicionar(
            "receita", Decimal("2500.00"), "Salário", "Trabalho"
        )
        self.assertEqual(transacao.id, 1)

        atualizada = self.servico.editar(
            transacao.id,
            tipo="despesa",
            valor=Decimal("125.50"),
            descricao="Conta de luz",
            categoria="Moradia",
        )
        self.assertEqual(atualizada.categoria, "Moradia")
        self.assertEqual(self.servico.listar(), (atualizada,))

        self.assertTrue(self.servico.excluir(transacao.id))
        self.assertEqual(self.servico.listar(), ())

    def test_rejeita_tipo_e_valor_invalidos(self):
        with self.assertRaises(ValueError):
            self.servico.adicionar(
                "investimento", Decimal("10.00"), "Aplicação", "Poupança"
            )

        with self.assertRaises(ValueError):
            self.servico.adicionar(
                "despesa", Decimal("0"), "Conta", "Moradia"
            )

    def test_editar_identificador_inexistente_gera_erro(self):
        with self.assertRaises(KeyError):
            self.servico.editar(
                999,
                tipo="despesa",
                valor=Decimal("10.00"),
                descricao="Conta",
                categoria="Moradia",
            )


if __name__ == "__main__":
    unittest.main()

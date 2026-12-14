import unittest
from contextlib import redirect_stdout
from decimal import Decimal
from io import StringIO
from unittest.mock import patch

from financeiro.dominio.modelos import Usuario
from financeiro.infraestrutura.repositorio import RepositorioTransacoesEmMemoria
from financeiro.dominio.servico import GerenciadorTransacoes
from financeiro.interface_usuario.terminal import AplicacaoControleFinanceiro


class TestAplicacaoControleFinanceiro(unittest.TestCase):
    def setUp(self):
        self.servico = GerenciadorTransacoes(RepositorioTransacoesEmMemoria())
        self.servico.adicionar(
            "receita", Decimal("2000.00"), "Salário", "Trabalho"
        )
        self.aplicacao = AplicacaoControleFinanceiro(
            self.servico, Usuario(nome="Maria")
        )

    def test_lista_registros_e_lista_vazia(self):
        saida = StringIO()
        with redirect_stdout(saida):
            self.aplicacao._listar()
            self.servico.excluir(1)
            self.aplicacao._listar()

        texto = saida.getvalue()
        self.assertIn("Salário", texto)
        self.assertIn("Nenhuma transação cadastrada.", texto)

    def test_edita_transacao_pela_interface(self):
        saida = StringIO()
        with patch(
            "builtins.input",
            side_effect=["1", "despesa", "125", "Conta", "Moradia"],
        ), redirect_stdout(saida):
            self.aplicacao._editar()

        self.assertIn("Salário", saida.getvalue())
        self.assertIn("--- Transações ---", saida.getvalue())
        transacao = self.servico.buscar(1)
        self.assertIsNotNone(transacao)
        self.assertEqual(transacao.tipo, "despesa")
        self.assertEqual(transacao.valor, Decimal("125"))

    def test_edicao_e_exclusao_de_ids_inexistentes(self):
        saida = StringIO()
        with patch("builtins.input", side_effect=["99", "99"]), redirect_stdout(
            saida
        ):
            self.aplicacao._editar()
            self.aplicacao._excluir()

        self.assertEqual(saida.getvalue().count("Transação não encontrada."), 2)

    def test_exclui_transacao_pela_interface(self):
        saida = StringIO()
        with patch(
            "builtins.input",
            side_effect=["1", "s"],
        ), redirect_stdout(saida):
            self.aplicacao._excluir()

        self.assertIsNone(self.servico.buscar(1))
        self.assertIn("--- Transações ---", saida.getvalue())
        self.assertIn("Salário", saida.getvalue())
        self.assertIn("Transação excluída com sucesso.", saida.getvalue())

    def test_opcao_invalida_mantem_menu_personalizado(self):
        saida = StringIO()
        with patch(
            "builtins.input", side_effect=["x", "0"]
        ), redirect_stdout(saida):
            self.aplicacao.executar()

        texto = saida.getvalue()
        self.assertIn("Controle Financeiro Pessoal - Maria", texto)
        self.assertIn("Opção inválida", texto)


if __name__ == "__main__":
    unittest.main()

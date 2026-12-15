import unittest
import asyncio
from contextlib import redirect_stdout
from decimal import Decimal
from io import StringIO
from unittest.mock import patch

from financeiro.domain.modelos import Usuario
from financeiro.infrastructure.repositorio import RepositorioTransacoesEmMemoria
from financeiro.domain.servico import GerenciadorTransacoes
from financeiro.view.terminal import AplicacaoControleFinanceiro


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

    def test_metodos_auxiliares_da_aplicacao(self):
        with patch("builtins.input", return_value="Maria"):
            self.assertEqual(
                self.aplicacao._solicitar_usuario().nome, "Maria"
            )
        with patch("builtins.input", return_value=""):
            self.assertEqual(
                self.aplicacao._solicitar_tipo("receita"), "receita"
            )
            self.assertEqual(
                self.aplicacao._solicitar_valor(Decimal("15.50")),
                Decimal("15.50"),
            )
            self.assertEqual(
                self.aplicacao._solicitar_texto("Descrição", "Atual"),
                "Atual",
            )
        with patch("builtins.input", return_value="1"):
            self.assertEqual(self.aplicacao._solicitar_id(), 1)

        asyncio.run(self.aplicacao._exibir_resumo())

    def test_metodos_adicionar_listar_editar_e_excluir(self):
        with patch(
            "builtins.input",
            side_effect=["receita", "100", "Bônus", "Trabalho"],
        ):
            self.aplicacao._adicionar()

        saida = StringIO()
        with redirect_stdout(saida):
            self.aplicacao._listar()
            self.aplicacao._exibir_transacao(self.servico.buscar(1))
        self.assertIn("Salário", saida.getvalue())
        self.assertIn("Bônus", saida.getvalue())

        with patch(
            "builtins.input",
            side_effect=["1", "", "", "", ""],
        ):
            self.aplicacao._editar()

        with patch("builtins.input", side_effect=["1", "n"]):
            self.aplicacao._excluir()

    def test_executar_todas_as_opcoes(self):
        saida = StringIO()
        inputs = [
            "1", "receita", "100", "Bônus", "Trabalho",
            "2",
            "5",
            "0",
        ]
        with patch("builtins.input", side_effect=inputs), redirect_stdout(saida):
            self.aplicacao.executar()

        texto = saida.getvalue()
        self.assertIn("Transação cadastrada com sucesso", texto)
        self.assertIn("--- Transações ---", texto)
        self.assertIn("Resumo financeiro", texto)
        self.assertIn("Até logo!", texto)

    def test_executar_solicita_usuario_e_opcoes_editar_e_excluir(self):
        aplicacao_sem_usuario = AplicacaoControleFinanceiro(
            self.servico
        )
        saida = StringIO()
        inputs = ["Maria", "3", "99", "4", "99", "0"]

        with patch("builtins.input", side_effect=inputs), redirect_stdout(saida):
            aplicacao_sem_usuario.executar()

        texto = saida.getvalue()
        self.assertIn("Controle Financeiro Pessoal - Maria", texto)
        self.assertIn("Transação não encontrada.", texto)
        self.assertIn("Até logo!", texto)

    def test_ponto_de_entrada_main(self):
        with patch(
            "financeiro.view.terminal.AplicacaoControleFinanceiro"
        ) as aplicacao:
            from financeiro.view.terminal import main

            main()

        aplicacao.return_value.executar.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()

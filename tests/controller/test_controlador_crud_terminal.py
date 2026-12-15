import unittest
from contextlib import redirect_stdout
from decimal import Decimal
from io import StringIO
from unittest.mock import patch

from financeiro.view.apresentador_terminal import ExibidorTerminal
from financeiro.controller.controlador_crud_terminal import GerenciadorOperacoesCrud
from financeiro.view.entrada_terminal import ColetorEntradaTerminal
from financeiro.domain.relatorios import GeradorResumoFinanceiroAssincrono
from financeiro.infrastructure.repositorio import RepositorioTransacoesEmMemoria
from financeiro.domain.servico import GerenciadorTransacoes


class TestGerenciadorOperacoesCrud(unittest.TestCase):
    def setUp(self):
        self.servico = GerenciadorTransacoes(RepositorioTransacoesEmMemoria())
        self.servico.adicionar(
            "receita", Decimal("2000.00"), "Salário", "Trabalho"
        )
        self.controlador = GerenciadorOperacoesCrud(
            servico=self.servico,
            entrada=ColetorEntradaTerminal(),
            apresentador=ExibidorTerminal(),
            gerador_resumo=GeradorResumoFinanceiroAssincrono(),
        )

    def test_adicionar_chama_o_servico_e_exibe_transacao(self):
        saida = StringIO()
        with patch(
            "builtins.input",
            side_effect=["despesa", "125", "Conta de luz", "Moradia"],
        ), redirect_stdout(saida):
            self.controlador.adicionar()

        texto = saida.getvalue()
        self.assertEqual(len(self.servico.listar()), 2)
        self.assertIn("Transação cadastrada com sucesso.", texto)
        self.assertIn("Despesa | R$ 125,00", texto)

    def test_editar_e_excluir_transacao(self):
        saida = StringIO()
        with patch(
            "builtins.input",
            side_effect=["1", "despesa", "125", "Conta", "Moradia"],
        ), redirect_stdout(saida):
            self.controlador.editar()

        self.assertIn("Salário", saida.getvalue())
        self.assertIn("--- Transações ---", saida.getvalue())
        transacao = self.servico.buscar(1)
        self.assertEqual(transacao.tipo, "despesa")
        self.assertEqual(transacao.valor, Decimal("125"))

        saida = StringIO()
        with patch(
            "builtins.input",
            side_effect=["1", "s"],
        ), redirect_stdout(saida):
            self.controlador.excluir()

        self.assertIsNone(self.servico.buscar(1))
        self.assertIn("--- Transações ---", saida.getvalue())
        self.assertIn("Conta", saida.getvalue())
        self.assertIn("Transação excluída com sucesso.", saida.getvalue())

    def test_cancelar_exclusao_mantem_transacao(self):
        saida = StringIO()
        with patch(
            "builtins.input",
            side_effect=["1", "n"],
        ), redirect_stdout(saida):
            self.controlador.excluir()

        self.assertIsNotNone(self.servico.buscar(1))
        self.assertIn("Exclusão cancelada.", saida.getvalue())

    def test_confirmacao_rejeita_resposta_invalida(self):
        saida = StringIO()
        with patch(
            "builtins.input",
            side_effect=["talvez", "sim"],
        ), redirect_stdout(saida):
            confirmada = self.controlador._entrada.solicitar_confirmacao(
                "Confirmar?"
            )

        self.assertTrue(confirmada)
        self.assertIn("Digite 's' para confirmar", saida.getvalue())

    def test_exclusao_retorna_falha_do_servico(self):
        saida = StringIO()
        with patch.object(
            self.servico, "excluir", return_value=False
        ), patch(
            "builtins.input", side_effect=["1", "s"]
        ), redirect_stdout(saida):
            self.controlador.excluir()

        self.assertIn("Transação não encontrada.", saida.getvalue())

    def test_listar_sem_transacoes_informa_lista_vazia(self):
        self.servico.excluir(1)
        saida = StringIO()
        with redirect_stdout(saida):
            self.controlador.listar()

        self.assertIn("Nenhuma transação cadastrada.", saida.getvalue())

    def test_editar_sem_transacoes_nao_solicita_id(self):
        self.servico.excluir(1)
        saida = StringIO()
        with patch("builtins.input") as entrada, redirect_stdout(saida):
            self.controlador.editar()

        entrada.assert_not_called()
        self.assertIn("Nenhuma transação cadastrada.", saida.getvalue())

    def test_excluir_sem_transacoes_nao_solicita_id(self):
        self.servico.excluir(1)
        saida = StringIO()
        with patch("builtins.input") as entrada, redirect_stdout(saida):
            self.controlador.excluir()

        entrada.assert_not_called()
        self.assertIn("Nenhuma transação cadastrada.", saida.getvalue())


if __name__ == "__main__":
    unittest.main()

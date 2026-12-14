import unittest
from contextlib import redirect_stdout
from decimal import Decimal
from io import StringIO

from financeiro.interface_usuario.apresentador_terminal import ExibidorTerminal
from financeiro.dominio.modelos import Transacao, Usuario
from financeiro.dominio.relatorios import ResumoFinanceiro


class TestExibidorTerminal(unittest.TestCase):
    def setUp(self):
        self.apresentador = ExibidorTerminal()

    def test_exibe_menu_personalizado(self):
        saida = StringIO()
        with redirect_stdout(saida):
            self.apresentador.exibir_menu(Usuario(nome="Maria"))

        texto = saida.getvalue()
        self.assertIn("Controle Financeiro Pessoal - Maria", texto)
        self.assertIn("1. Cadastrar transação", texto)

    def test_exibe_lista_vazia(self):
        saida = StringIO()
        with redirect_stdout(saida):
            resultado = self.apresentador.exibir_transacoes(())

        self.assertFalse(resultado)
        self.assertIn("Nenhuma transação cadastrada.", saida.getvalue())

    def test_exibe_transacao(self):
        transacao = Transacao(
            1, "despesa", Decimal("2500.01"), "Aluguel", "Moradia"
        )
        saida = StringIO()
        with redirect_stdout(saida):
            self.apresentador.exibir_transacao(transacao)

        self.assertIn("Despesa | R$ 2500,01 | Aluguel", saida.getvalue())

    def test_exibe_alerta_do_resumo(self):
        resumo = ResumoFinanceiro(
            total_receitas=Decimal("2500.00"),
            total_despesas=Decimal("2500.01"),
            saldo=Decimal("-0.01"),
            totais_por_categoria={"Moradia": Decimal("2500.01")},
        )
        saida = StringIO()
        with redirect_stdout(saida):
            self.apresentador.exibir_resumo(resumo)

        texto = saida.getvalue()
        self.assertIn("ALERTA", texto)
        self.assertIn("R$ 0,01", texto)


if __name__ == "__main__":
    unittest.main()

import unittest
from contextlib import redirect_stdout
from decimal import Decimal
from io import StringIO
from unittest.mock import patch

from financeiro.view.entrada_terminal import ColetorEntradaTerminal
from financeiro.view.entrada_terminal import formatar_moeda


class TestColetorEntradaTerminal(unittest.TestCase):
    def setUp(self):
        self.entrada = ColetorEntradaTerminal()

    def test_solicita_nome_ignorando_nome_vazio(self):
        saida = StringIO()
        with patch(
            "builtins.input", side_effect=["   ", " Maria "]
        ), redirect_stdout(saida):
            usuario = self.entrada.solicitar_usuario()

        self.assertEqual(usuario.nome, "Maria")
        self.assertIn("Nome não pode ficar vazio", saida.getvalue())

    def test_solicita_tipo_com_valor_atual(self):
        with patch("builtins.input", return_value=""):
            tipo = self.entrada.solicitar_tipo("receita")
        self.assertEqual(tipo, "receita")

    def test_solicita_tipo_rejeita_valor_invalido(self):
        saida = StringIO()
        with patch(
            "builtins.input", side_effect=["investimento", "despesa"]
        ), redirect_stdout(saida):
            tipo = self.entrada.solicitar_tipo()

        self.assertEqual(tipo, "despesa")
        self.assertIn("O tipo deve ser", saida.getvalue())

    def test_solicita_valor_formatado(self):
        with patch("builtins.input", return_value="25,50"):
            valor = self.entrada.solicitar_valor()
        self.assertEqual(str(valor).replace(".", ","), "25,50")

    def test_solicita_valor_atual_e_rejeita_valor_invalido(self):
        saida = StringIO()
        with patch(
            "builtins.input", side_effect=["abc", "30,25"]
        ), redirect_stdout(saida):
            valor = self.entrada.solicitar_valor(Decimal("10.00"))

        self.assertEqual(valor, Decimal("30.25"))
        self.assertIn("Digite um valor positivo", saida.getvalue())

    def test_solicita_valor_atual_quando_campo_fica_vazio(self):
        with patch("builtins.input", return_value=""):
            valor = self.entrada.solicitar_valor(Decimal("10.00"))
        self.assertEqual(valor, Decimal("10.00"))
        self.assertEqual(formatar_moeda(Decimal("10.5")), "10,50")

    def test_solicita_id_valido(self):
        with patch("builtins.input", return_value="7"):
            id_transacao = self.entrada.solicitar_id()
        self.assertEqual(id_transacao, 7)

    def test_solicita_id_rejeita_valor_invalido(self):
        saida = StringIO()
        with patch("builtins.input", side_effect=["abc", "7"]), redirect_stdout(
            saida
        ):
            id_transacao = self.entrada.solicitar_id()

        self.assertEqual(id_transacao, 7)
        self.assertIn("Digite um ID inteiro", saida.getvalue())

    def test_solicita_texto_valido_e_rejeita_vazio(self):
        saida = StringIO()
        with patch(
            "builtins.input", side_effect=["   ", "Descrição válida"]
        ), redirect_stdout(saida):
            texto = self.entrada.solicitar_texto("Descrição")

        self.assertEqual(texto, "Descrição válida")
        self.assertIn("Este campo não pode ficar vazio", saida.getvalue())

    def test_solicita_texto_mantem_valor_atual(self):
        with patch("builtins.input", return_value=""):
            texto = self.entrada.solicitar_texto("Descrição", "Atual")
        self.assertEqual(texto, "Atual")


if __name__ == "__main__":
    unittest.main()

import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from financeiro.interface_usuario.entrada_terminal import ColetorEntradaTerminal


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

    def test_solicita_valor_formatado(self):
        with patch("builtins.input", return_value="25,50"):
            valor = self.entrada.solicitar_valor()
        self.assertEqual(str(valor).replace(".", ","), "25,50")

    def test_solicita_id_valido(self):
        with patch("builtins.input", return_value="7"):
            id_transacao = self.entrada.solicitar_id()
        self.assertEqual(id_transacao, 7)


if __name__ == "__main__":
    unittest.main()

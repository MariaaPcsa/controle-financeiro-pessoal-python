import unittest

from financeiro.utils.validar_texto import validar_texto


class TestValidarTexto(unittest.TestCase):
    def test_remove_espacos_laterais(self):
        self.assertEqual(
            validar_texto("  Salário  ", "Descrição"),
            "Salário",
        )

    def test_rejeita_texto_vazio(self):
        with self.assertRaises(ValueError):
            validar_texto("   ", "Descrição")


if __name__ == "__main__":
    unittest.main()

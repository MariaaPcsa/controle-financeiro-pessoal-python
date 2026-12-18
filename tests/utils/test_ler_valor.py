import unittest
from decimal import Decimal

from financeiro.utils.ler_valor import ler_valor


class TestLerValor(unittest.TestCase):
    def test_le_valores_com_virgula_ou_ponto(self):
        self.assertEqual(ler_valor("25,50"), Decimal("25.50"))
        self.assertEqual(ler_valor("25.50"), Decimal("25.50"))

    def test_rejeita_valores_invalidos(self):
        for entrada in ("abc", "0", "-2", "1.234"):
            with self.subTest(entrada=entrada):
                with self.assertRaises(ValueError):
                    ler_valor(entrada)


if __name__ == "__main__":
    unittest.main()

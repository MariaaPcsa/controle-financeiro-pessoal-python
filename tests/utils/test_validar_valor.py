import unittest
from decimal import Decimal

from financeiro.utils.validar_valor import validar_valor


class TestValidarValor(unittest.TestCase):
    def test_valida_valor_positivo(self):
        self.assertEqual(validar_valor(Decimal("25.50")), Decimal("25.50"))

    def test_rejeita_valores_invalidos(self):
        for entrada in (Decimal("0"), Decimal("-1"), Decimal("NaN"), None):
            with self.subTest(entrada=entrada):
                with self.assertRaises(ValueError):
                    validar_valor(entrada)


if __name__ == "__main__":
    unittest.main()

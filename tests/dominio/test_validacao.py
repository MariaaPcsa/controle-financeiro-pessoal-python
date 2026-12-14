import unittest
from decimal import Decimal

from financeiro.dominio.validacao import ler_id, ler_valor


class TestValidacao(unittest.TestCase):
    def test_le_valores_com_virgula_ou_ponto(self):
        self.assertEqual(ler_valor("25,50"), Decimal("25.50"))
        self.assertEqual(ler_valor("25.50"), Decimal("25.50"))

    def test_regex_rejeita_valores_e_ids_invalidos(self):
        for entrada in ("abc", "0", "-2", "1.234"):
            with self.subTest(entrada=entrada):
                with self.assertRaises(ValueError):
                    ler_valor(entrada)

        for entrada in ("0", "-1", "1.5", "abc"):
            with self.subTest(entrada=entrada):
                with self.assertRaises(ValueError):
                    ler_id(entrada)


if __name__ == "__main__":
    unittest.main()

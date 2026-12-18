import unittest

from financeiro.utils.validar_tipo import validar_tipo


class TestValidarTipo(unittest.TestCase):
    def test_normaliza_tipo_valido(self):
        self.assertEqual(validar_tipo(" RECEITA "), "receita")
        self.assertEqual(validar_tipo("Despesa"), "despesa")

    def test_rejeita_tipo_invalido(self):
        with self.assertRaises(ValueError):
            validar_tipo("salario")


if __name__ == "__main__":
    unittest.main()

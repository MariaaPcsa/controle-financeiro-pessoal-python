import unittest

from financeiro.utils.ler_id import ler_id


class TestLerId(unittest.TestCase):
    def test_le_id_inteiro_maior_que_zero(self):
        self.assertEqual(ler_id(" 12 "), 12)

    def test_rejeita_ids_invalidos(self):
        for entrada in ("0", "-1", "1.5", "abc"):
            with self.subTest(entrada=entrada):
                with self.assertRaises(ValueError):
                    ler_id(entrada)


if __name__ == "__main__":
    unittest.main()

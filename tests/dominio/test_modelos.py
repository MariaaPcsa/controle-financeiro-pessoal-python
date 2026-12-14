import unittest
from dataclasses import FrozenInstanceError
from decimal import Decimal

from financeiro.dominio.modelos import Transacao, Usuario


class TestUsuario(unittest.TestCase):
    def test_armazena_nome(self):
        usuario = Usuario(nome="Maria")
        self.assertEqual(usuario.nome, "Maria")


class TestTransacao(unittest.TestCase):
    def test_cria_transacao_imutavel(self):
        transacao = Transacao(
            1, "despesa", Decimal("80.00"), "Internet", "Moradia"
        )

        self.assertEqual(transacao.id, 1)
        self.assertEqual(transacao.tipo, "despesa")
        self.assertEqual(transacao.valor, Decimal("80.00"))

        with self.assertRaises(FrozenInstanceError):
            transacao.valor = Decimal("90.00")


if __name__ == "__main__":
    unittest.main()

import asyncio
import unittest
from decimal import Decimal

from financeiro.dominio.modelos import Transacao
from financeiro.dominio.relatorios import (
    GeradorResumoFinanceiroAssincrono,
    gerar_resumo_assincrono,
)
from financeiro.infraestrutura.repositorio import RepositorioTransacoesEmMemoria
from financeiro.dominio.servico import GerenciadorTransacoes


class TestGeradorResumoFinanceiroAssincrono(unittest.TestCase):
    def test_calcula_resumo_assincrono(self):
        servico = GerenciadorTransacoes(RepositorioTransacoesEmMemoria())
        servico.adicionar(
            "receita", Decimal("2000.00"), "Salário", "Trabalho"
        )
        servico.adicionar(
            "despesa", Decimal("350.50"), "Aluguel", "Moradia"
        )

        resumo = asyncio.run(
            gerar_resumo_assincrono(servico.listar())
        )

        self.assertEqual(resumo.total_receitas, Decimal("2000.00"))
        self.assertEqual(resumo.total_despesas, Decimal("350.50"))
        self.assertEqual(resumo.saldo, Decimal("1649.50"))
        self.assertEqual(
            resumo.totais_por_categoria["Moradia"], Decimal("350.50")
        )

    def test_classe_delegacao_retorna_resumo(self):
        transacoes = (
            Transacao(
                1, "receita", Decimal("100.00"), "Salário", "Trabalho"
            ),
        )
        resumo = asyncio.run(
            GeradorResumoFinanceiroAssincrono().gerar(transacoes)
        )
        self.assertEqual(resumo.saldo, Decimal("100.00"))


if __name__ == "__main__":
    unittest.main()

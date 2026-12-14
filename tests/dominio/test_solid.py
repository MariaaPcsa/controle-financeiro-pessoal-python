import asyncio
import unittest
from decimal import Decimal
from typing import Dict, Optional, Sequence, Tuple

from financeiro.dominio.contratos import (
    ContratoGeradorResumo,
    ContratoRepositorioLeitura,
    ContratoRepositorioEscrita,
    ContratoRepositorioTransacoes,
)
from financeiro.dominio.modelos import Transacao
from financeiro.dominio.relatorios import (
    GeradorResumoFinanceiroAssincrono,
    ResumoFinanceiro,
)
from financeiro.dominio.servico import GerenciadorTransacoes
from financeiro.infraestrutura.repositorio import RepositorioTransacoesEmMemoria


class RepositorioAlternativo(ContratoRepositorioTransacoes):
    def __init__(self) -> None:
        self._dados: Dict[int, Transacao] = {}

    def adicionar(self, transacao: Transacao) -> None:
        self._dados[transacao.id] = transacao

    def buscar(self, id_transacao: int) -> Optional[Transacao]:
        return self._dados.get(id_transacao)

    def listar(self) -> Tuple[Transacao, ...]:
        return tuple(self._dados.values())

    def atualizar(self, transacao: Transacao) -> None:
        if transacao.id not in self._dados:
            raise KeyError("Transação não encontrada.")
        self._dados[transacao.id] = transacao

    def excluir(self, id_transacao: int) -> bool:
        return self._dados.pop(id_transacao, None) is not None


class GeradorResumoAlternativo(ContratoGeradorResumo):
    async def gerar(
        self,
        transacoes: Sequence[Transacao],
    ) -> ResumoFinanceiro:
        return ResumoFinanceiro(
            total_receitas=Decimal("0"),
            total_despesas=Decimal("0"),
            saldo=Decimal("0"),
            totais_por_categoria={},
        )


class TestAplicacaoSOLID(unittest.TestCase):
    def test_lsp_repositorio_alternativo_substitui_memoria(self):
        repositorio = RepositorioAlternativo()
        servico = GerenciadorTransacoes(repositorio)

        transacao = servico.adicionar(
            "receita", Decimal("100"), "Salário", "Trabalho"
        )

        self.assertEqual(servico.buscar(transacao.id), transacao)
        self.assertTrue(servico.excluir(transacao.id))
        self.assertIsNone(servico.buscar(transacao.id))

    def test_ocp_novo_gerador_extende_sem_alterar_consumidor(self):
        resultado = asyncio.run(
            GeradorResumoAlternativo().gerar(())
        )
        self.assertEqual(resultado.saldo, Decimal("0"))

    def test_dip_servico_recebe_contrato_de_repositorio(self):
        servico = GerenciadorTransacoes(RepositorioTransacoesEmMemoria())
        self.assertIsInstance(
            servico._repositorio,
            ContratoRepositorioTransacoes,
        )

    def test_isp_contratos_separam_leitura_e_escrita(self):
        metodos_leitura = set(ContratoRepositorioLeitura.__abstractmethods__)
        metodos_escrita = set(ContratoRepositorioEscrita.__abstractmethods__)

        self.assertEqual(metodos_leitura, {"buscar", "listar"})
        self.assertEqual(
            metodos_escrita,
            {"adicionar", "atualizar", "excluir"},
        )

    def test_gerador_assincrono_atende_contrato_solid(self):
        self.assertIsInstance(
            GeradorResumoFinanceiroAssincrono(),
            ContratoGeradorResumo,
        )


if __name__ == "__main__":
    unittest.main()

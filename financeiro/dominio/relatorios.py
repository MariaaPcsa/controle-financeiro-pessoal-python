import asyncio
from dataclasses import dataclass
from decimal import Decimal
from typing import Dict, Sequence

from financeiro.dominio.contratos import ContratoGeradorResumo
from financeiro.dominio.modelos import Transacao


@dataclass(frozen=True)
class ResumoFinanceiro:
    total_receitas: Decimal
    total_despesas: Decimal
    saldo: Decimal
    totais_por_categoria: Dict[str, Decimal]


class GeradorResumoFinanceiroAssincrono(ContratoGeradorResumo):
    async def gerar(
        self, transacoes: Sequence[Transacao]
    ) -> ResumoFinanceiro:
        return await gerar_resumo_assincrono(transacoes)


def gerar_resumo(transacoes: Sequence[Transacao]) -> ResumoFinanceiro:
    receitas = [
        transacao for transacao in transacoes
        if transacao.tipo == "receita"
    ]
    despesas = [
        transacao for transacao in transacoes
        if transacao.tipo == "despesa"
    ]
    total_receitas = sum(
        (transacao.valor for transacao in receitas), Decimal("0")
    )
    total_despesas = sum(
        (transacao.valor for transacao in despesas), Decimal("0")
    )
    totais_por_categoria: Dict[str, Decimal] = {}

    for transacao in despesas:
        totais_por_categoria[transacao.categoria] = (
            totais_por_categoria.get(transacao.categoria, Decimal("0"))
            + transacao.valor
        )

    return ResumoFinanceiro(
        total_receitas=total_receitas,
        total_despesas=total_despesas,
        saldo=total_receitas - total_despesas,
        totais_por_categoria=totais_por_categoria,
    )


async def gerar_resumo_assincrono(
    transacoes: Sequence[Transacao],
) -> ResumoFinanceiro:
    return await asyncio.to_thread(gerar_resumo, tuple(transacoes))

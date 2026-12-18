from dataclasses import replace
from decimal import Decimal
from typing import Optional, Tuple

from financeiro.domain.contratos import (
    ContratoRepositorioTransacoes,
    ContratoServicoTransacoes,
)
from financeiro.domain.modelos import Transacao
from financeiro.utils.validar_texto import validar_texto
from financeiro.utils.validar_tipo import validar_tipo
from financeiro.utils.validar_valor import validar_valor


class GerenciadorTransacoes(ContratoServicoTransacoes):
    def __init__(self, repositorio: ContratoRepositorioTransacoes) -> None:
        self._repositorio = repositorio
        transacoes_existentes = repositorio.listar()
        self._proximo_id = max(
            (transacao.id for transacao in transacoes_existentes),
            default=0,
        ) + 1

    def adicionar(
        self, tipo: str, valor: Decimal, descricao: str, categoria: str
    ) -> Transacao:
        transacao = Transacao(
            id=self._proximo_id,
            tipo=validar_tipo(tipo),
            valor=validar_valor(valor),
            descricao=validar_texto(descricao, "descrição"),
            categoria=validar_texto(categoria, "categoria"),
        )
        self._repositorio.adicionar(transacao)
        self._proximo_id += 1
        return transacao

    def buscar(self, id_transacao: int) -> Optional[Transacao]:
        return self._repositorio.buscar(id_transacao)

    def listar(self) -> Tuple[Transacao, ...]:
        return self._repositorio.listar()

    def editar(
        self,
        id_transacao: int,
        *,
        tipo: str,
        valor: Decimal,
        descricao: str,
        categoria: str,
    ) -> Transacao:
        atual = self.buscar(id_transacao)
        if atual is None:
            raise KeyError("Transação não encontrada.")

        atualizada = replace(
            atual,
            tipo=validar_tipo(tipo),
            valor=validar_valor(valor),
            descricao=validar_texto(descricao, "descrição"),
            categoria=validar_texto(categoria, "categoria"),
        )
        self._repositorio.atualizar(atualizada)
        return atualizada

    def excluir(self, id_transacao: int) -> bool:
        return self._repositorio.excluir(id_transacao)

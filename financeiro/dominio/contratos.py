from __future__ import annotations

from abc import ABC, abstractmethod
from decimal import Decimal
from typing import TYPE_CHECKING, Optional, Sequence, Tuple

from financeiro.dominio.modelos import Transacao

if TYPE_CHECKING:
    from financeiro.dominio.relatorios import ResumoFinanceiro


class ContratoRepositorioLeitura(ABC):
    @abstractmethod
    def buscar(self, id_transacao: int) -> Optional[Transacao]:
        raise NotImplementedError

    @abstractmethod
    def listar(self) -> Tuple[Transacao, ...]:
        raise NotImplementedError


class ContratoRepositorioEscrita(ABC):
    @abstractmethod
    def adicionar(self, transacao: Transacao) -> None:
        raise NotImplementedError

    @abstractmethod
    def atualizar(self, transacao: Transacao) -> None:
        raise NotImplementedError

    @abstractmethod
    def excluir(self, id_transacao: int) -> bool:
        raise NotImplementedError


class ContratoRepositorioTransacoes(
    ContratoRepositorioLeitura,
    ContratoRepositorioEscrita,
):
    pass


class ContratoServicoTransacoes(ABC):
    @abstractmethod
    def adicionar(
        self,
        tipo: str,
        valor: Decimal,
        descricao: str,
        categoria: str,
    ) -> Transacao:
        raise NotImplementedError

    @abstractmethod
    def buscar(self, id_transacao: int) -> Optional[Transacao]:
        raise NotImplementedError

    @abstractmethod
    def listar(self) -> Tuple[Transacao, ...]:
        raise NotImplementedError

    @abstractmethod
    def editar(
        self,
        id_transacao: int,
        *,
        tipo: str,
        valor: Decimal,
        descricao: str,
        categoria: str,
    ) -> Transacao:
        raise NotImplementedError

    @abstractmethod
    def excluir(self, id_transacao: int) -> bool:
        raise NotImplementedError


class ContratoGeradorResumo(ABC):
    @abstractmethod
    async def gerar(
        self,
        transacoes: Sequence[Transacao],
    ) -> ResumoFinanceiro:
        raise NotImplementedError

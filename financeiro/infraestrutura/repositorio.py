from typing import Dict, Optional, Tuple

from financeiro.dominio.contratos import ContratoRepositorioTransacoes
from financeiro.dominio.modelos import Transacao


class RepositorioTransacoesEmMemoria(ContratoRepositorioTransacoes):
    def __init__(self) -> None:
        self._transacoes: Dict[int, Transacao] = {}

    def adicionar(self, transacao: Transacao) -> None:
        self._transacoes[transacao.id] = transacao

    def buscar(self, id_transacao: int) -> Optional[Transacao]:
        return self._transacoes.get(id_transacao)

    def listar(self) -> Tuple[Transacao, ...]:
        return tuple(self._transacoes.values())

    def atualizar(self, transacao: Transacao) -> None:
        if transacao.id not in self._transacoes:
            raise KeyError("Transação não encontrada.")
        self._transacoes[transacao.id] = transacao

    def excluir(self, id_transacao: int) -> bool:
        if id_transacao not in self._transacoes:
            return False
        del self._transacoes[id_transacao]
        return True

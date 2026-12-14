import asyncio
from decimal import Decimal
from typing import Optional

from financeiro.interface_usuario.apresentador_terminal import ExibidorTerminal
from financeiro.interface_usuario.controlador_crud_terminal import GerenciadorOperacoesCrud
from financeiro.interface_usuario.entrada_terminal import ColetorEntradaTerminal
from financeiro.dominio.contratos import (
    ContratoGeradorResumo,
    ContratoServicoTransacoes,
)
from financeiro.dominio.modelos import Usuario
from financeiro.infraestrutura.repositorio import RepositorioTransacoesEmMemoria
from financeiro.dominio.servico import GerenciadorTransacoes
from financeiro.dominio.relatorios import GeradorResumoFinanceiroAssincrono


class AplicacaoControleFinanceiro:
    def __init__(
        self,
        servico: Optional[ContratoServicoTransacoes] = None,
        usuario: Optional[Usuario] = None,
        gerador_resumo: Optional[ContratoGeradorResumo] = None,
    ) -> None:
        self.servico = servico or GerenciadorTransacoes(RepositorioTransacoesEmMemoria())
        self.usuario = usuario
        self._gerador_resumo = gerador_resumo or GeradorResumoFinanceiroAssincrono()
        self._entrada = ColetorEntradaTerminal()
        self._apresentador = ExibidorTerminal()
        self._crud = GerenciadorOperacoesCrud(
            servico=self.servico,
            entrada=self._entrada,
            apresentador=self._apresentador,
            gerador_resumo=self._gerador_resumo,
        )

    def executar(self) -> None:
        if self.usuario is None:
            self.usuario = self._entrada.solicitar_usuario()

        while True:
            self._exibir_menu()
            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                self._crud.adicionar()
            elif opcao == "2":
                self._crud.listar()
            elif opcao == "3":
                self._crud.editar()
            elif opcao == "4":
                self._crud.excluir()
            elif opcao == "5":
                asyncio.run(self._exibir_resumo())
            elif opcao == "0":
                print("Até logo!")
                break
            else:
                print("Opção inválida. Escolha uma opção do menu.")

    def _exibir_menu(self) -> None:
        self._apresentador.exibir_menu(self.usuario)

    @staticmethod
    def _solicitar_usuario() -> Usuario:
        return ColetorEntradaTerminal.solicitar_usuario()

    def _solicitar_tipo(
        self, valor_atual: Optional[str] = None
    ) -> str:
        return self._entrada.solicitar_tipo(valor_atual)

    def _solicitar_valor(
        self, valor_atual: Optional[Decimal] = None
    ) -> Decimal:
        return self._entrada.solicitar_valor(valor_atual)

    def _solicitar_texto(
        self, mensagem: str, valor_atual: Optional[str] = None
    ) -> str:
        return self._entrada.solicitar_texto(mensagem, valor_atual)

    def _solicitar_id(self) -> int:
        return self._entrada.solicitar_id()

    def _adicionar(self) -> None:
        self._crud.adicionar()

    def _listar(self) -> None:
        self._crud.listar()

    def _editar(self) -> None:
        self._crud.editar()

    def _excluir(self) -> None:
        self._crud.excluir()

    async def _exibir_resumo(self) -> None:
        await self._crud.exibir_resumo()

    @staticmethod
    def _exibir_transacao(transacao) -> None:
        ExibidorTerminal().exibir_transacao(transacao)


def main() -> None:
    AplicacaoControleFinanceiro().executar()

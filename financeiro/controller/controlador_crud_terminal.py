from financeiro.commands.adicionar_transacao import AdicionarTransacaoCommand
from financeiro.commands.editar_transacao import EditarTransacaoCommand
from financeiro.commands.excluir_transacao import ExcluirTransacaoCommand
from financeiro.commands.exibir_relatorios import ExibirRelatoriosCommand
from financeiro.commands.listar_transacoes import ListarTransacoesCommand
from financeiro.view.apresentador_terminal import ExibidorTerminal
from financeiro.view.entrada_terminal import ColetorEntradaTerminal
from financeiro.domain.contratos import (
    ContratoGeradorResumo,
    ContratoServicoTransacoes,
)


class GerenciadorOperacoesCrud:
    def __init__(
        self,
        servico: ContratoServicoTransacoes,
        entrada: ColetorEntradaTerminal,
        apresentador: ExibidorTerminal,
        gerador_resumo: ContratoGeradorResumo,
    ) -> None:
        self._servico = servico
        self._entrada = entrada
        self._apresentador = apresentador
        self._adicionar = AdicionarTransacaoCommand(
            servico, entrada, apresentador, gerador_resumo
        )
        self._editar = EditarTransacaoCommand(
            servico, entrada, apresentador
        )
        self._excluir = ExcluirTransacaoCommand(
            servico, entrada, apresentador
        )
        self._listar = ListarTransacoesCommand(
            servico, apresentador
        )
        self._exibir_relatorios = ExibirRelatoriosCommand(
            servico, apresentador, gerador_resumo
        )

    def adicionar(self) -> None:
        self._adicionar.execute()

    def listar(self) -> None:
        self._listar.execute()

    def editar(self) -> None:
        self._editar.execute()

    def excluir(self) -> None:
        self._excluir.execute()

    async def exibir_resumo(self) -> None:
        await self._exibir_relatorios.execute()

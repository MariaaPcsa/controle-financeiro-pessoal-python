from financeiro.commands.adicionar_transacao import AdicionarTransacaoCommand
from financeiro.commands.editar_transacao import EditarTransacaoCommand
from financeiro.commands.excluir_transacao import ExcluirTransacaoCommand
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
        self._gerador_resumo = gerador_resumo
        self._adicionar = AdicionarTransacaoCommand(
            servico, entrada, apresentador, gerador_resumo
        )
        self._editar = EditarTransacaoCommand(
            servico, entrada, apresentador
        )
        self._excluir = ExcluirTransacaoCommand(
            servico, entrada, apresentador
        )

    def adicionar(self) -> None:
        self._adicionar.execute()

    def listar(self) -> None:
        transacoes = self._servico.listar()
        self._apresentador.exibir_transacoes(transacoes)

    def editar(self) -> None:
        self._editar.execute()

    def excluir(self) -> None:
        self._excluir.execute()

    async def exibir_resumo(self) -> None:
        resumo = await self._gerador_resumo.gerar(
            self._servico.listar()
        )
        self._apresentador.exibir_resumo(resumo)

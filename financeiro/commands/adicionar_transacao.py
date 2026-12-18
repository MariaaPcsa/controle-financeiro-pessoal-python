import asyncio

from financeiro.commands.exibir_relatorios import ExibirRelatoriosCommand
from financeiro.domain.contratos import (
    ContratoGeradorResumo,
    ContratoServicoTransacoes,
)
from financeiro.domain.modelos import CATEGORIAS_SUGERIDAS
from financeiro.view.apresentador_terminal import ExibidorTerminal
from financeiro.view.entrada_terminal import ColetorEntradaTerminal


class AdicionarTransacaoCommand:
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
        self._exibir_relatorios = ExibirRelatoriosCommand(
            servico, apresentador, gerador_resumo
        )

    async def exibir_resumo(self) -> None:
        await self._exibir_relatorios.execute()

    def execute(self) -> None:
        tipo = self._entrada.solicitar_tipo()
        valor = self._entrada.solicitar_valor()
        descricao = self._entrada.solicitar_texto("Descrição")
        sugestoes = ", ".join(CATEGORIAS_SUGERIDAS)
        categoria = self._entrada.solicitar_texto(
            "Categoria (sugestões: {})".format(sugestoes)
        )
        transacao = self._servico.adicionar(
            tipo, valor, descricao, categoria
        )
        print("Transação cadastrada com sucesso. ID: {}".format(transacao.id))
        self._apresentador.exibir_transacao(transacao)
        asyncio.run(self.exibir_resumo())

from financeiro.domain.contratos import (
    ContratoGeradorResumo,
    ContratoServicoTransacoes,
)
from financeiro.view.apresentador_terminal import ExibidorTerminal


class ExibirRelatoriosCommand:
    def __init__(
        self,
        servico: ContratoServicoTransacoes,
        apresentador: ExibidorTerminal,
        gerador_resumo: ContratoGeradorResumo,
    ) -> None:
        self._servico = servico
        self._apresentador = apresentador
        self._gerador_resumo = gerador_resumo

    async def execute(self) -> None:
        resumo = await self._gerador_resumo.gerar(
            self._servico.listar()
        )
        self._apresentador.exibir_resumo(resumo)

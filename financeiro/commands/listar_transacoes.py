from financeiro.domain.contratos import ContratoServicoTransacoes
from financeiro.view.apresentador_terminal import ExibidorTerminal


class ListarTransacoesCommand:
    def __init__(
        self,
        servico: ContratoServicoTransacoes,
        apresentador: ExibidorTerminal,
    ) -> None:
        self._servico = servico
        self._apresentador = apresentador

    def execute(self) -> None:
        transacoes = self._servico.listar()
        self._apresentador.exibir_transacoes(transacoes)

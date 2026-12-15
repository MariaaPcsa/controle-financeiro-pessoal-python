from financeiro.domain.contratos import ContratoServicoTransacoes
from financeiro.view.apresentador_terminal import ExibidorTerminal
from financeiro.view.entrada_terminal import ColetorEntradaTerminal


class ExcluirTransacaoCommand:
    def __init__(
        self,
        servico: ContratoServicoTransacoes,
        entrada: ColetorEntradaTerminal,
        apresentador: ExibidorTerminal,
    ) -> None:
        self._servico = servico
        self._entrada = entrada
        self._apresentador = apresentador

    def execute(self) -> None:
        transacoes = self._servico.listar()
        if not transacoes:
            self._apresentador.exibir_transacoes(transacoes)
            return

        self._apresentador.exibir_transacoes(transacoes)
        id_transacao = self._entrada.solicitar_id()
        transacao = self._servico.buscar(id_transacao)
        if transacao is None:
            print("Transação não encontrada.")
            return

        self._apresentador.exibir_transacao(transacao)
        confirmada = self._entrada.solicitar_confirmacao(
            "Deseja confirmar a exclusão desta transação?"
        )
        if not confirmada:
            print("Exclusão cancelada.")
            return

        if self._servico.excluir(id_transacao):
            print("Transação excluída com sucesso.")
        else:
            print("Transação não encontrada.")

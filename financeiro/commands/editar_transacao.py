from financeiro.domain.contratos import ContratoServicoTransacoes
from financeiro.view.apresentador_terminal import ExibidorTerminal
from financeiro.view.entrada_terminal import ColetorEntradaTerminal


class EditarTransacaoCommand:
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

        print("Deixe um campo vazio para manter o valor atual.")
        atualizada = self._servico.editar(
            id_transacao,
            tipo=self._entrada.solicitar_tipo(transacao.tipo),
            valor=self._entrada.solicitar_valor(transacao.valor),
            descricao=self._entrada.solicitar_texto(
                "Descrição", transacao.descricao
            ),
            categoria=self._entrada.solicitar_texto(
                "Categoria", transacao.categoria
            ),
        )
        print("Transação atualizada com sucesso.")
        self._apresentador.exibir_transacao(atualizada)

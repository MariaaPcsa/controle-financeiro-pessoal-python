import asyncio

from financeiro.interface_usuario.apresentador_terminal import ExibidorTerminal
from financeiro.interface_usuario.entrada_terminal import ColetorEntradaTerminal
from financeiro.dominio.contratos import (
    ContratoGeradorResumo,
    ContratoServicoTransacoes,
)
from financeiro.dominio.modelos import CATEGORIAS_SUGERIDAS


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

    def adicionar(self) -> None:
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

    def listar(self) -> None:
        transacoes = self._servico.listar()
        self._apresentador.exibir_transacoes(transacoes)

    def editar(self) -> None:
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

    def excluir(self) -> None:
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

    async def exibir_resumo(self) -> None:
        resumo = await self._gerador_resumo.gerar(
            self._servico.listar()
        )
        self._apresentador.exibir_resumo(resumo)

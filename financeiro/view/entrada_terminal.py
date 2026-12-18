from decimal import Decimal
from typing import Optional

from financeiro.domain.modelos import Usuario
from financeiro.utils.ler_id import ler_id
from financeiro.utils.ler_valor import ler_valor
from financeiro.utils.validar_tipo import validar_tipo


def formatar_moeda(valor: Decimal) -> str:
    return "{:.2f}".format(valor).replace(".", ",")


class ColetorEntradaTerminal:
    @staticmethod
    def solicitar_usuario() -> Usuario:
        while True:
            nome = input("Digite seu nome: ").strip()
            if nome:
                return Usuario(nome=nome)
            print("Nome não pode ficar vazio.")

    def solicitar_tipo(
        self, valor_atual: Optional[str] = None
    ) -> str:
        while True:
            sufixo = " [{}]".format(valor_atual) if valor_atual else ""
            entrada = input(
                "Tipo (receita/despesa){}: ".format(sufixo)
            ).strip()
            if not entrada and valor_atual:
                return valor_atual
            try:
                return validar_tipo(entrada)
            except ValueError as erro:
                print(erro)

    def solicitar_valor(
        self, valor_atual: Optional[Decimal] = None
    ) -> Decimal:
        while True:
            sufixo = (
                " [{}]".format(formatar_moeda(valor_atual))
                if valor_atual is not None
                else ""
            )
            entrada = input("Valor{}: ".format(sufixo)).strip()
            if not entrada and valor_atual is not None:
                return valor_atual
            try:
                return ler_valor(entrada)
            except ValueError as erro:
                print(erro)

    def solicitar_texto(
        self, mensagem: str, valor_atual: Optional[str] = None
    ) -> str:
        while True:
            sufixo = " [{}]".format(valor_atual) if valor_atual else ""
            entrada = input("{}{}: ".format(mensagem, sufixo)).strip()
            if not entrada and valor_atual:
                return valor_atual
            if entrada:
                return entrada
            print("Este campo não pode ficar vazio.")

    def solicitar_id(self) -> int:
        while True:
            try:
                return ler_id(input("ID da transação: "))
            except ValueError as erro:
                print(erro)

    def solicitar_confirmacao(self, mensagem: str) -> bool:
        while True:
            resposta = input("{} (s/n): ".format(mensagem)).strip().lower()
            if resposta in ("s", "sim"):
                return True
            if resposta in ("n", "nao", "não"):
                return False
            print("Digite 's' para confirmar ou 'n' para cancelar.")

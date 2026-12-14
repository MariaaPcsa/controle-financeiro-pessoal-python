from decimal import Decimal

from financeiro.dominio.modelos import Transacao
from financeiro.dominio.relatorios import ResumoFinanceiro


def formatar_moeda(valor: Decimal) -> str:
    return "{:.2f}".format(valor).replace(".", ",")


class ExibidorTerminal:
    def exibir_menu(self, usuario=None) -> None:
        titulo = "Controle Financeiro Pessoal"
        if usuario is not None:
            titulo = "{} - {}".format(titulo, usuario.nome)
        print(
            "\n=== {} ===\n".format(titulo)
            + "1. Cadastrar transação\n"
            "2. Listar transações\n"
            "3. Editar transação\n"
            "4. Excluir transação\n"
            "5. Exibir resumo financeiro (assíncrono)\n"
            "0. Sair"
        )

    def exibir_transacoes(self, transacoes) -> bool:
        if not transacoes:
            print("Nenhuma transação cadastrada.")
            return False

        print("\n--- Transações ---")
        for transacao in transacoes:
            self.exibir_transacao(transacao)
        return True

    def exibir_transacao(self, transacao: Transacao) -> None:
        print(
            "ID: {} | {} | R$ {} | {} | Categoria: {}".format(
                transacao.id,
                transacao.tipo.capitalize(),
                formatar_moeda(transacao.valor),
                transacao.descricao,
                transacao.categoria,
            )
        )

    def exibir_resumo(self, resumo: ResumoFinanceiro) -> None:
        print("\n--- Resumo financeiro ---")
        print("Total de receitas: R$ {}".format(
            formatar_moeda(resumo.total_receitas)
        ))
        print("Total de despesas: R$ {}".format(
            formatar_moeda(resumo.total_despesas)
        ))
        print("Saldo: R$ {}".format(formatar_moeda(resumo.saldo)))
        if resumo.saldo < 0:
            print(
                "ALERTA: as despesas superaram as receitas em R$ {}.".format(
                    formatar_moeda(abs(resumo.saldo))
                )
            )
        if resumo.totais_por_categoria:
            print("Despesas por categoria:")
            for categoria, total in resumo.totais_por_categoria.items():
                print("  {}: R$ {}".format(categoria, formatar_moeda(total)))
        else:
            print("Nenhuma despesa cadastrada.")

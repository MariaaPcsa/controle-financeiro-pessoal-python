from financeiro.domain.relatorios import GeradorResumoFinanceiroAssincrono
from financeiro.infrastructure.repositorio import RepositorioTransacoesEmMemoria
from financeiro.domain.servico import GerenciadorTransacoes
from financeiro.view.terminal import AplicacaoControleFinanceiro


def main() -> None:
    repositorio = RepositorioTransacoesEmMemoria()
    servico = GerenciadorTransacoes(repositorio)
    gerador_resumo = GeradorResumoFinanceiroAssincrono()
    AplicacaoControleFinanceiro(
        servico=servico,
        gerador_resumo=gerador_resumo,
    ).executar()


if __name__ == "__main__":
    main()

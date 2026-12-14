from financeiro.dominio.relatorios import GeradorResumoFinanceiroAssincrono
from financeiro.infraestrutura.repositorio import RepositorioTransacoesEmMemoria
from financeiro.dominio.servico import GerenciadorTransacoes
from financeiro.interface_usuario.terminal import AplicacaoControleFinanceiro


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

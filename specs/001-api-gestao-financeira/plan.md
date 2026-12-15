# Plano — Gestão Financeira Pessoal

## Contexto

Aplicação acadêmica de controle financeiro executada por terminal. O projeto
foi organizado em módulos por responsabilidade e demonstra os cinco princípios
SOLID sem adicionar API HTTP, banco de dados ou persistência em arquivos.

> O diretório `001-api-gestao-financeira` preserva o identificador do
> planejamento original. Atualmente não existe API HTTP.

## Escopo implementado

- Cadastrar, listar, editar e excluir receitas e despesas.
- Solicitar o nome do usuário no início da sessão.
- Exibir totais de receitas, despesas, saldo e alerta financeiro.
- Listar as transações antes da edição para permitir escolher o ID.
- Mostrar a transação e solicitar confirmação antes da exclusão.
- Ao escolher exclusão, listar as transações antes de solicitar o ID.
- Armazenar dados apenas em memória durante a execução.
- Validar opções, tipos, valores, identificadores e textos.
- Executar o cálculo do relatório em uma thread assíncrona.
- Executar testes separados por responsabilidade.

## Estrutura atual

```text
controle_financeiro.py

financeiro/
├── view/
│   ├── terminal.py
│   ├── entrada_terminal.py
│   └── apresentador_terminal.py
├── controller/
│   └── controlador_crud_terminal.py
├── commands/
│   ├── adicionar_transacao.py
│   ├── editar_transacao.py
│   └── excluir_transacao.py
├── domain/
│   ├── contratos.py
│   ├── modelos.py
│   ├── servico.py
│   ├── validacao.py
│   └── relatorios.py
└── infrastructure/
    └── repositorio.py

tests/
├── view/
├── controller/
├── domain/
└── infrastructure/
```

## Responsabilidades dos componentes

| Componente | Responsabilidade |
|---|---|
| `AplicacaoControleFinanceiro` | Iniciar a sessão, exibir o menu e encaminhar opções. |
| `ColetorEntradaTerminal` | Solicitar dados e repetir entradas inválidas até obter um valor válido. |
| `ExibidorTerminal` | Exibir menu, transações e resumo financeiro. |
| `GerenciadorOperacoesCrud` | Coordenar cadastro, listagem, edição e exclusão no terminal. |
| `GerenciadorTransacoes` | Aplicar regras de negócio e operações CRUD nas transações. |
| `RepositorioTransacoesEmMemoria` | Persistir temporariamente as transações em um dicionário. |
| `GeradorResumoFinanceiroAssincrono` | Calcular receitas, despesas, saldo e totais por categoria. |
| `contratos.py` | Definir os contratos usados pela aplicação e pelas implementações. |

## Aplicação dos princípios SOLID

- **SRP:** cada classe concentra uma responsabilidade específica.
- **OCP:** novos geradores de resumo ou repositórios podem implementar os
  contratos existentes.
- **LSP:** uma implementação alternativa de repositório pode substituir
  `RepositorioTransacoesEmMemoria` sem alterar o comportamento esperado.
- **ISP:** leitura e escrita do repositório são contratos separados.
- **DIP:** domínio e apresentação dependem dos contratos em
  `financeiro/domain/contratos.py`, não diretamente da implementação concreta.

Os contratos principais são:

- `ContratoRepositorioLeitura`
- `ContratoRepositorioEscrita`
- `ContratoRepositorioTransacoes`
- `ContratoServicoTransacoes`
- `ContratoGeradorResumo`

## Fluxo principal

```text
controle_financeiro.py
        ↓
RepositorioTransacoesEmMemoria
        ↓
GerenciadorTransacoes
        ↓
AplicacaoControleFinanceiro
        ↓
ColetorEntradaTerminal / ExibidorTerminal
        ↓
GerenciadorOperacoesCrud
```

Ao escolher a opção `3`, o sistema:

1. Lista todas as transações cadastradas.
2. Solicita o ID da transação que será alterada.
3. Mantém o valor atual quando o usuário deixa cada campo vazio.
4. Atualiza e exibe a transação editada.

O ponto de composição em `controle_financeiro.py` cria as implementações
concretas e informa suas dependências aos componentes de domínio e apresentação.

## Validação

### Dados

- `ler_valor()` usa regex para aceitar valores positivos com até duas casas
  decimais e também converte vírgula ou ponto em `Decimal`.
- `ler_id()` usa regex para aceitar somente IDs inteiros maiores que zero.
- `validar_tipo()` aceita somente `receita` ou `despesa`.
- `validar_texto()` remove espaços laterais e rejeita campos vazios.

### Testes

Os testes são separados pelas mesmas camadas da implementação:

- `tests/view/` e `tests/controller/`: view e operações CRUD.
- `tests/domain/`: modelos, serviço, relatórios, validação e testes SOLID.
- `tests/infrastructure/`: repositório em memória.

Comandos de validação:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -t . -p "test_*.py" -v
.\.venv\Scripts\python.exe controle_financeiro.py
```

## Limitações conhecidas

- O perfil é apenas o nome informado para a sessão atual.
- Não existe autenticação, senha ou separação de contas.
- Os dados são perdidos ao encerrar o programa.
- Não existe API HTTP, banco de dados, persistência em arquivos ou interface gráfica.
- A separação em camadas é didática e não implementa Clean Architecture ou
  Arquitetura Hexagonal completas.

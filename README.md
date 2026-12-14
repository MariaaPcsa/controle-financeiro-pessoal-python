# Controle Financeiro Pessoal

Aplicação de terminal para cadastrar, consultar, editar e excluir receitas e
despesas. Os dados ficam em memória e são perdidos ao encerrar o programa.
Ao iniciar, a aplicação pede o nome do usuário e o mostra no menu. Esse perfil
é apenas para personalizar a sessão: não há senha, login, contas separadas ou
persistência. Não há dependências externas.

## Preparar e executar no Windows

Requer Python 3.9 ou superior. O projeto usa somente a biblioteca padrão do
Python, então não é necessário instalar pacotes com `pip`.

Abra o PowerShell na pasta do projeto. Se ainda não tiver uma `.venv`, crie-a:

```powershell
python -m venv .venv
```

Ative o ambiente virtual:

```powershell
.\.venv\Scripts\Activate.ps1
```

Se o PowerShell bloquear a ativação de scripts, você pode executar os comandos
com o Python da `.venv` diretamente, sem ativá-la:

```powershell
.\.venv\Scripts\python.exe controle_financeiro.py
```

Com a `.venv` ativada, inicie a aplicação:

```powershell
python controle_financeiro.py
```


### Opções do menu

| Tecla | Ação |
|---|---|
| `1` | Cadastrar receita ou despesa |
| `2` | Listar transações |
| `3` | Editar uma transação pelo ID |
| `4` | Listar as transações, escolher pelo ID e confirmar a exclusão |
| `5` | Exibir resumo de receitas, despesas, saldo e alerta de limite |
| `0` | Sair |

Ao abrir o programa, informe seu nome quando solicitado. O nome não pode ficar
em branco e será exibido no título do menu durante essa execução.

Cadastre primeiro a receita (por exemplo, descrição `Salário` e valor
`2500`). Ao cadastrar cada transação, o sistema mostra seus dados e atualiza
imediatamente o total de receitas, despesas e saldo. Se as despesas
acumuladas ultrapassarem as receitas cadastradas, será exibido um alerta com
o valor excedido. O resumo também pode ser consultado pela opção `5`.

## Executar os testes

Com a `.venv` ativada:

```powershell
python -m unittest discover -s tests -v
```

Ou sem ativar a `.venv`:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Os testes exercitam as classes da aplicação: `AplicacaoControleFinanceiro`,
`ColetorEntradaTerminal`, `ExibidorTerminal`, `GerenciadorTransacoes`,
`RepositorioTransacoesEmMemoria`, `Transacao`, `Usuario` e `ResumoFinanceiro`.
Também verificam operações CRUD, entradas inválidas,
alertas financeiros e comportamento do menu. Isso cobre os comportamentos
testados, mas não representa uma medição percentual de cobertura de linhas.
Os testes ficam separados por responsabilidade nas pastas
`tests/interface_usuario/`, `tests/dominio/` e `tests/infraestrutura/`.

### Medir a cobertura dos testes

Com o ambiente virtual ativado, instale o `coverage` e execute os testes com
medição de cobertura:

```powershell
python -m pip install coverage
python -m coverage erase
python -m coverage run -m unittest discover -s tests -v
python -m coverage report -m
```

Sem ativar o ambiente virtual:

```powershell
.\.venv\Scripts\python.exe -m pip install coverage
.\.venv\Scripts\python.exe -m coverage erase
.\.venv\Scripts\python.exe -m coverage run -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m coverage report -m
```

Para abrir um relatório detalhado no navegador:

```powershell
python -m coverage html
Start-Process ".\htmlcov\index.html"
```

Sem ativar o ambiente virtual:

```powershell
.\.venv\Scripts\python.exe -m coverage html
Start-Process ".\htmlcov\index.html"
```

Para exigir uma cobertura mínima de 100%:

```powershell
python -m coverage report --fail-under=100
```

Cobertura de 100% significa que todas as linhas mensuradas foram executadas
pelos testes. Ela não garante que todas as situações e comportamentos possíveis
estão corretamente testados.

Para sair do ambiente virtual depois de usar o projeto:

```powershell
deactivate
```

## Roteiro de demonstração

Inicie a aplicação, informe seu nome e siga esta sequência no menu:

1. Escolha `1` e cadastre `receita`, `2500`, `Salário`, `Trabalho`.
2. Escolha `1` e cadastre `despesa`, `350,50`, `Aluguel`, `Moradia`.
3. Escolha `2` para listar as duas transações.
4. Escolha `5` para gerar o resumo financeiro assíncrono.
5. Escolha `3`; a lista será exibida, informe o ID `2` e pressione Enter nos três primeiros campos;
   altere a categoria para `Casa`.
6. Escolha `4`; a lista será exibida, informe o ID `2` e confirme a exclusão.
7. Escolha `0` para sair.


## Arquitetura utilizada

O projeto usa uma **arquitetura em camadas simples e modular** e aplica os
cinco princípios **SOLID**:

- **SRP:** terminal, entrada, apresentação, CRUD, serviço, validação e repositório têm responsabilidades separadas.
- **OCP:** novas implementações podem ser criadas a partir dos contratos sem alterar os consumidores.
- **LSP:** `RepositorioTransacoesEmMemoria` e futuras implementações podem substituir `ContratoRepositorioTransacoes` mantendo o mesmo comportamento.
- **ISP:** os contratos foram divididos em leitura, escrita, serviço financeiro e geração de resumo.
- **DIP:** apresentação e domínio dependem de contratos abstratos; `controle_financeiro.py` realiza a composição das implementações concretas.

| Camada / módulo | Responsabilidade |
|---|---|
| Interface do usuário — `financeiro/interface_usuario/` | Coordena o terminal, entrada, apresentação e operações CRUD. |
| Coordenação — `financeiro/interface_usuario/terminal.py` | Coordena o loop do menu e encaminha as ações. |
| CRUD — `financeiro/interface_usuario/controlador_crud_terminal.py` | Executa adicionar, listar, editar e excluir. |
| Domínio — `financeiro/dominio/` | Contém modelos, regras financeiras, validação e relatórios. |
| Serviço — `financeiro/dominio/servico.py` | Aplica as regras do CRUD e coordena as operações financeiras. |
| Repositório — `financeiro/infraestrutura/repositorio.py` | Implementa o armazenamento em memória em `RepositorioTransacoesEmMemoria`. |
| Modelos — `financeiro/dominio/modelos.py` | Representa os dados com `Usuario` e `Transacao`. |
| Apoio — `financeiro/dominio/validacao.py` e `financeiro/dominio/relatorios.py` | Valida entradas e calcula o resumo financeiro. |
| Contratos SOLID — `financeiro/dominio/contratos.py` | Define contratos separados para leitura, escrita, serviço financeiro e geração de resumo. |

A organização por pastas é:

```text
financeiro/
├── interface_usuario/
│   ├── terminal.py
│   ├── entrada_terminal.py
│   ├── apresentador_terminal.py
│   └── controlador_crud_terminal.py
├── dominio/
│   ├── modelos.py
│   ├── servico.py
│   ├── validacao.py
│   ├── relatorios.py
│   └── contratos.py
└── infraestrutura/
    └── repositorio.py

tests/
├── interface_usuario/
├── dominio/
└── infraestrutura/
```

O fluxo principal é:

```text
controle_financeiro.py
        ↓
AplicacaoControleFinanceiro (coordenação)
        ↓
ColetorEntradaTerminal + ExibidorTerminal
        ↓
GerenciadorOperacoesCrud
        ↓
GerenciadorTransacoes (regras da aplicação)
        ↓
RepositorioTransacoesEmMemoria (implementação)
```

O serviço recebe uma instância concreta de `RepositorioTransacoesEmMemoria` e coordena
o armazenamento em memória. Os dados são temporários e desaparecem ao
encerrar o programa.

Esta é uma separação em camadas didática; o projeto **não implementa a
arquitetura completa Clean Architecture ou Hexagonal**.

### Aplicação do princípio SRP

| Princípio | Aplicação no projeto |
|---|---|
| S — Responsabilidade Única | `AplicacaoControleFinanceiro` coordena o menu; `GerenciadorOperacoesCrud` executa operações CRUD; `ColetorEntradaTerminal` coleta dados; `ExibidorTerminal` exibe resultados; `GerenciadorTransacoes` aplica regras; `RepositorioTransacoesEmMemoria` persiste dados; `GeradorResumoFinanceiroAssincrono` calcula relatórios. |

## Conceitos demonstrados

| Conceito | Onde demonstrar |
|---|---|
| `if`, `elif`, `else` e `while` | `financeiro/interface_usuario/terminal.py`: menu e repetição da aplicação |
| Laço `for` | `financeiro/interface_usuario/apresentador_terminal.py` e `financeiro/dominio/relatorios.py`: listagem e categorias |
| Strings e regex | `financeiro/dominio/validacao.py`: normalização e validação de valores e IDs |
| Listas e tuplas | `financeiro/dominio/relatorios.py` filtra receitas/despesas em listas; o repositório retorna uma tupla |
| Conjuntos e dicionários | `financeiro/dominio/modelos.py` define os tipos válidos em um conjunto; `financeiro/infraestrutura/repositorio.py` armazena por ID em dicionário |
| Funções | Validadores, formatador de moeda e cálculo de relatório |
| Programação assíncrona | `financeiro/dominio/relatorios.py` executa o cálculo com `asyncio.to_thread`; opção `5` aguarda o resultado |
| SRP e separação de responsabilidades | Consulte [Arquitetura utilizada](#arquitetura-utilizada): cada módulo possui uma responsabilidade principal |
| TDD e testes unitários | `tests/test_*.py` testam cada responsabilidade e o resumo assíncrono usando `unittest` |
| Organização de projeto | `financeiro/` separa terminal, serviço, repositório, validação, modelos e relatórios; `controle_financeiro.py` é o ponto de entrada |
| Aplicação de gestão financeira | O menu oferece o fluxo completo de cadastro, consulta, atualização, exclusão e resumo |

O relatório assíncrono é um exemplo didático: o cálculo é enviado para uma
thread para não bloquear a interface caso o processamento cresça. Para os
dados pequenos mantidos em memória neste projeto, a execução síncrona também
seria suficiente.

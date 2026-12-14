# Especificação — Sistema de Controle Financeiro Pessoal

**Status:** implementado  
**Abordagem:** SDD (desenvolvimento guiado por especificação)  
**Fonte:** orientações da reunião e material do desafio de treinamento

## 1. Resumo executivo

O desafio propõe a criação, em Python, de um sistema simples para gerenciamento de transações financeiras pessoais. A aplicação deve funcionar exclusivamente no terminal, apresentar um menu interativo e permitir operações CRUD — criar, consultar, atualizar e excluir transações.

O foco é praticar fundamentos de Python, como variáveis, estruturas de dados, condicionais, laços, funções e manipulação de strings. A solução mínima deve ser acessível a iniciantes e não depende de banco de dados, arquivos, APIs ou interface gráfica.

## 2. Objetivo do desafio

Consolidar o aprendizado dos conceitos fundamentais de Python por meio da implementação de uma ferramenta funcional de controle financeiro pessoal. O participante deverá praticar lógica, estruturas de dados e fluxo de execução, além de percorrer as etapas básicas de definição, implementação e teste de um programa.

## 3. Escopo do projeto

### Dentro do escopo

- Aplicação executada localmente por linha de comando.
- Menu textual para orientar as operações.
- Entrada de dados pelo comando `input()`.
- Cadastro, listagem, edição e exclusão de transações.
- Perfil simples de usuário com nome, sem senha ou autenticação.
- Armazenamento temporário dos dados durante a execução do programa.
- Validação básica das opções do menu e dos dados informados.
- Entrega executável como arquivo Python (`.py`).

### Fora do escopo obrigatório

- APIs, serviços web ou comunicação com servidores.
- Interface gráfica ou aplicação web.
- Banco de dados.
- Leitura ou gravação de arquivos para persistência.
- Uso do Postman.
- Autenticação, múltiplos usuários ou sincronização entre dispositivos.
- Relatórios ou análises financeiras avançadas.

Os dados podem ser mantidos em memória, por exemplo, em uma lista de dicionários. Nesse caso, serão perdidos quando o programa for encerrado; persistência não faz parte deste desafio.

## 4. Requisitos funcionais

Os requisitos abaixo definem uma base mínima executável. Os campos sugeridos para uma transação podem ser simplificados pelo instrutor, se necessário.

| ID | Requisito |
|---|---|
| RF-01 | O sistema deve exibir um menu com opções para cadastrar, listar, editar e excluir transações, além de sair. |
| RF-02 | O sistema deve permitir cadastrar uma transação com identificador, tipo (receita ou despesa), valor positivo, descrição e categoria. Para despesas, deve ser possível informar categorias básicas como água, luz e telefone. |
| RF-03 | O sistema deve atribuir um identificador a cada transação, de modo que ela possa ser selecionada para edição ou exclusão. |
| RF-04 | O sistema deve listar as transações cadastradas e seus dados principais. Quando não houver registros, deve informar que a lista está vazia. |
| RF-05 | O sistema deve permitir editar os dados de uma transação existente, incluindo sua categoria. |
| RF-06 | O sistema deve permitir excluir uma transação existente após identificá-la. |
| RF-07 | O sistema deve informar quando o identificador escolhido não corresponder a uma transação cadastrada. |
| RF-08 | O sistema deve rejeitar opções de menu inválidas e permitir que o usuário tente novamente sem encerrar inesperadamente. |
| RF-09 | O sistema deve validar que o valor informado é numérico e maior que zero. |
| RF-10 | O sistema deve continuar apresentando o menu até que o usuário escolha a opção de sair. |
| RF-11 | Após cadastrar uma transação, o sistema deve exibi-la e atualizar os totais de receitas, despesas e saldo; deve alertar quando as despesas acumuladas ultrapassarem as receitas cadastradas. |
| RF-12 | Ao iniciar, o sistema deve solicitar um nome não vazio e exibi-lo no menu durante a sessão atual. O nome não representa uma conta autenticada e não é persistido. |
| RF-13 | Antes de excluir uma transação existente, o sistema deve mostrar seus dados e solicitar confirmação. |

**Modelo mínimo sugerido:** `id`, `tipo`, `valor`, `descricao` e `categoria`. Para despesas, exemplos de categorias são água, luz e telefone. A categoria pode ser informada pelo usuário para permitir outras despesas também. Data da transação e observações podem ser acrescentadas como melhorias, mas não são necessárias para o primeiro funcionamento.

## 5. Requisitos não funcionais

| ID | Requisito |
|---|---|
| RNF-01 | A aplicação deve ser executável em um ambiente com Python instalado, usando o terminal ou prompt de comando. |
| RNF-02 | A interação deve ocorrer por mensagens textuais e entradas fornecidas pelo usuário no terminal. |
| RNF-03 | A implementação mínima deve usar apenas recursos básicos da linguagem e não depender de serviços externos. |
| RNF-04 | As mensagens devem ser claras o suficiente para indicar opções, erros de entrada e resultados das operações. |
| RNF-05 | O código deve ser legível e organizado, com nomes compreensíveis e fluxo de execução fácil de acompanhar. |
| RNF-06 | O programa não deve encerrar de forma inesperada diante de uma opção inválida ou de um valor que não possa ser convertido em número. |

## 6. Tecnologias permitidas e restrições

### Permitidas para a solução mínima

- Python.
- Terminal ou prompt de comando.
- `input()` e `print()`.
- Tipos e estruturas básicas, como strings, números, listas e dicionários.
- Condicionais, laços e funções.
- Bibliotecas padrão, caso sejam úteis, sem necessidade de instalar dependências.

### Restrições do desafio

- A execução e a interface devem permanecer no terminal.
- A entrega mínima esperada é um arquivo `.py` executável.
- Banco de dados e leitura/gravação de arquivos são conteúdos de uma trilha intermediária e não são requisitos aqui.
- Não é necessário criar API, aplicação web, interface gráfica ou coleção do Postman.

## 7. Dúvidas levantadas e respostas fornecidas

O material fornecido não registra perguntas específicas feitas por participantes. As orientações disponíveis esclarecem os seguintes pontos:

| Dúvida/tema | Resposta conforme a reunião |
|---|---|
| É necessário criar uma API ou serviço web? | Não. O desafio é uma aplicação de linha de comando. |
| É necessário criar uma interface gráfica ou usar Postman? | Não. A interação é feita por menus e `input()` no terminal. |
| É necessário usar banco de dados ou arquivos? | Não. Esses tópicos pertencem a uma trilha intermediária e não são requisitos do desafio. |
| É preciso aplicar SOLID ou outras práticas avançadas? | Não. São melhorias opcionais para participantes que já tenham esse conhecimento. |
| Qual é o foco principal? | Praticar os fundamentos de Python e concluir um sistema funcional, adequado também a iniciantes. |

## 8. Critérios de aceite

A entrega será considerada conforme quando:

1. Um arquivo `.py` iniciar sem exigir servidor, banco de dados ou interface adicional.
2. O programa apresentar um menu textual e aceitar as opções pelo terminal.
3. O usuário conseguir cadastrar e listar uma ou mais receitas e despesas, incluindo a categoria de cada transação.
4. O usuário conseguir editar e excluir uma transação selecionada, inclusive alterando sua categoria.
5. Uma transação inexistente e entradas inválidas forem tratadas com mensagens compreensíveis, sem interromper abruptamente o programa.
6. O valor não puder ser cadastrado como zero, negativo ou texto não numérico.
7. O menu permanecer disponível após cada operação até a escolha de saída.
8. As operações CRUD funcionarem durante a execução atual. Não se exige que os dados sejam preservados após encerrar o programa.
9. A implementação respeitar as restrições de escopo definidas nesta especificação.
10. Após cada cadastro, os dados da transação e o resumo atualizado forem exibidos; quando o total de despesas superar o total de receitas, o sistema informar o valor excedido.
11. Ao iniciar, o sistema solicitar um nome, rejeitar a entrada vazia e personalizar o menu com o nome informado.
12. Ao excluir uma transação, o sistema mostrar seus dados e só removê-la após confirmação positiva.

## 9. Sugestões de implementação para iniciantes em Python

1. Comece desenhando o menu e definindo o que cada opção fará antes de escrever toda a lógica.
2. Armazene as transações em uma lista. Cada transação pode ser um dicionário com `id`, `tipo`, `valor`, `descricao` e `categoria`.
3. Use um laço `while` para repetir o menu até a opção de saída.
4. Use `if`/`elif`/`else` para encaminhar cada opção do menu.
5. Separe as operações em funções simples, por exemplo: `adicionar_transacao`, `listar_transacoes`, `editar_transacao` e `excluir_transacao`.
6. Converta e valide os dados numéricos com cuidado; trate entradas que não possam ser convertidas antes de continuar.
7. Gere identificadores sequenciais com um contador simples, evitando depender de recursos avançados.
8. Teste manualmente o caminho normal e situações como lista vazia, opção inválida, valor não numérico e identificador inexistente.
9. Implemente primeiro o CRUD mínimo. Adicione melhorias somente depois de confirmar que o fluxo principal funciona.

## 10. Funcionalidades mínimas e opcionais

### Mínimas obrigatórias

- Menu interativo no terminal.
- Cadastrar uma receita ou despesa com valor, descrição e categoria; para despesas, categorias como água, luz e telefone.
- Listar transações cadastradas.
- Editar uma transação existente.
- Excluir uma transação existente, exibindo a lista antes da seleção.
- Mostrar os dados da transação e pedir confirmação antes de excluí-la.
- Identificar transações para edição e exclusão.
- Validar entradas inválidas, identificadores e valores positivos.
- Repetir o menu até o usuário escolher sair.

### Opcionais — melhorias e conceitos avançados

- Exibir saldo total, total de receitas e total de despesas.
- Filtrar ou agrupar transações por categoria.
- Registrar datas e pesquisar por período.
- Ordenar transações por valor, data ou tipo.
- Separar a aplicação em módulos ou adotar uma estrutura mais elaborada.
- Aplicar princípios SOLID e outras boas práticas de arquitetura.
- Persistir dados em arquivos ou banco de dados, somente como extensão fora dos requisitos mínimos e após a trilha correspondente.
- Criar testes automatizados para as regras da aplicação.

As funcionalidades opcionais não devem impedir a conclusão da versão mínima nem alterar a restrição de execução exclusivamente pelo terminal.

## 11. Requisitos acadêmicos atuais

Para este projeto acadêmico, os conceitos a seguir são requisitos de
demonstração, embora fossem opcionais na versão mínima descrita acima:

- condicionais, laços, strings, regex, listas, tuplas, conjuntos, dicionários
  e funções;
- programação assíncrona aplicada ao relatório financeiro;
- arquitetura modular em camadas, princípio DIP do SOLID e padrão Repository;
- testes unitários automatizados com `unittest`;
- roteiro demonstrável de execução pelo terminal.

Essa extensão mantém as restrições funcionais originais: a interface continua
sendo de terminal, os dados permanecem em memória e não são adicionados banco
de dados, arquivos de persistência ou serviços externos. A aplicação pode ser
iniciada por `controle_financeiro.py`; detalhes dos módulos, testes e roteiro
estão no `README.md`.

O nome informado no início identifica somente a sessão atual. Senhas,
autenticação e separação de dados entre contas continuam fora do escopo.

A arquitetura implementada é uma separação didática em camadas: interface,
serviço, repositório, modelos e módulos de apoio. `ServicoFinanceiro` depende
da abstração `RepositorioTransacoes`, implementada atualmente por
`RepositorioEmMemoria`. Essa estrutura aplica DIP e o padrão Repository, mas
não pretende ser uma implementação completa de Clean Architecture ou
arquitetura Hexagonal. Consulte a seção **Arquitetura utilizada** do README
para o fluxo entre módulos.

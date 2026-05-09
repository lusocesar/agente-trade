# StrategyQuant X — Referência Completa do Software

> **Tipo de documento:** Manual de referência exaustivo — descreve o software módulo a módulo, feature a feature.
> **Complementa:** `research-strategyquant-x.md` (playbook operacional / workflow-oriented).
> **Data de compilação:** Maio 2026 | **Versão de referência:** Build 143 (v. 143.2708, Janeiro 2026)
> **Idioma:** Português de Portugal (PT-PT)

---

## Índice

1. [História e Empresa](#1-história-e-empresa)
2. [Arquitectura e Tecnologia](#2-arquitectura-e-tecnologia)
3. [Módulos do SQX — Referência Exaustiva](#3-módulos-do-sqx--referência-exaustiva)
   - 3.1 Builder
   - 3.2 AlgoWizard
   - 3.3 Optimizer
   - 3.4 Retester / Backtester
   - 3.5 Robustness Tests
   - 3.6 Walk-Forward Analyzer (WFA / WFM)
   - 3.7 Portfolio Builder / Portfolio Composer
   - 3.8 QuantAnalyzer
   - 3.9 QuantDataManager
   - 3.10 Custom Snippets / Code Editor
   - 3.11 Project / Databank
   - 3.12 Task Scheduler / Custom Projects
   - 3.13 StockPicker Engine
4. [Sistema de Building Blocks](#4-sistema-de-building-blocks)
5. [Linguagens e Código](#5-linguagens-e-código)
6. [Algoritmos de Geração e Optimização](#6-algoritmos-de-geração-e-optimização)
7. [Métricas e Estatísticas](#7-métricas-e-estatísticas)
8. [Gestão de Risco e Money Management](#8-gestão-de-risco-e-money-management)
9. [Integração de Dados](#9-integração-de-dados)
10. [Requisitos de Sistema](#10-requisitos-de-sistema)
11. [Licenciamento](#11-licenciamento)
12. [Limitações e Bugs Conhecidos](#12-limitações-e-bugs-conhecidos)
13. [Comunidade e Ecossistema](#13-comunidade-e-ecossistema)
14. [Outros Produtos e Parcerias](#14-outros-produtos-e-parcerias)
15. [Reviews e Críticas Honestas (2024–2026)](#15-reviews-e-críticas-honestas-20242026)
16. [Casos de Uso Documentados](#16-casos-de-uso-documentados)
17. [Linha Temporal de Versões](#17-linha-temporal-de-versões)

---

## 1. História e Empresa

### 1.1 Fundação e Fundador

| Campo | Detalhe |
|-------|---------|
| Nome legal | StrategyQuant s.r.o. |
| Fundador e CEO | Maros Fric |
| Ano de fundação | 2010 |
| Sede | Korunní 2569/108, Vinohrady, Praha 10, 101 00 — República Checa |
| Dimensão da equipa (2024) | 1–25 colaboradores (fontes externas indicam menos de 25; dados D&B apontam para < 10) |
| Clientes | 2.500+ em 42 países (declarado pela empresa) |
| Presença académica | Madrid University, Link Campus University, Soochow University, Shenzhen University |

A empresa nasceu com a missão de democratizar as ferramentas quantitativas de hedge funds para o retalho. Maros Fric é o arquitecto técnico e rosto público; o desenvolvimento centra-se em Praga (nota: fontes iniciais mencionavam Brno por erro — a sede é em Praga, não Brno).

Referências: [Tracxn](https://tracxn.com/d/companies/strategyquant/__wMX3NyMNrKp_m-eW8H7FRC8euhJ08A8DxFYS2CZzfrE) | [D&B](https://www.dnb.com/business-directory/company-profiles.strategyquant_sro.8da3d4ba9a3a223a15ab23935adfbd0c.html)

---

### 1.2 Filosofia e Abordagem

- **Genetic programming** como motor central de geração de estratégias.
- Ênfase em robustez estatística sobre "cherry-picking" manual.
- Posicionamento "retail-friendly": a intenção declarada é tornar acessíveis ao trader de retalho as ferramentas que antes só hedge funds podiam usar.
- Roadmap público disponível em [roadmap.strategyquant.com](https://roadmap.strategyquant.com).
- Código exportado é sempre legível (não obfuscado), ao contrário de alternativas.

---

### 1.3 Linha do Tempo de Produtos

| Período | Produto | Principais Características |
|---------|---------|---------------------------|
| 2005–2009 | Raízes / versões iniciais | Foco em Forex MT4, geração básica de estratégias (verificar) |
| 2010–2012 | StrategyQuant 3 (SQ3) | Formato de estratégia fixo e codificado (hard-coded); backtesting interno; exportação MQL4 |
| 2012–2016 | SQ3 (maturação) | Build 3.8.x — adição progressiva de indicadores; base de utilizadores estabelecida |
| 2016–2018 | Desenvolvimento do SQX (nome interno: "GenBuilder") | Reescrita completa do motor; arquitectura de snippets em Java; suporte a múltiplos exporters |
| 2018 | StrategyQuant X — lançamento (build ~100) | Lançado após o verão de 2018; suporte MQL4, MQL5, EasyLanguage, cAlgo |
| 2021–2023 | Builds 130–137 | AlgoWizard redesenhado (build 136); StockPicker engine; WFA Matrix; melhorias de estabilidade |
| 2023–2024 | Builds 138–142 | Portfolio Composer (build 141); Broker Profiles (build 141); indicadores VWAP e smoothing (build 142); PortfolioMaster integrado |
| Jan. 2026 | Build 143 | AlgoWizard reescrito de raiz; AI que gera estratégias por texto; ATR Risk-Based Sizing; maior estabilidade |

> **Nota:** Não existe um "SQ4" oficial como produto separado — a transição foi directamente de SQ3 para SQX (StrategyQuant X). Internamente, o SQX é por vezes referenciado como "SQ4" em ficheiros e URLs.

Referências: [What's New](https://strategyquant.com/whatsnew/) | [Build 137](https://strategyquant.com/blog/strategyquant-x-137-is-released/) | [Build 143](https://strategyquant.com/blog/strategyquant-build-143-ai-that-builds-your-trading-strategies/) | [Build 142](https://strategyquant.com/blog/strategyquant-build-142-whats-new/)

---

## 2. Arquitectura e Tecnologia

### 2.1 Linguagem e Runtime

- **Linguagem interna:** Java. Todo o motor de backtesting, geração genética, snippets e plugins são escritos em Java.
- **Runtime incluído:** O SQX distribui o seu próprio Java Runtime Environment (pasta `/j64` na instalação), pelo que o utilizador não precisa de instalar Java separadamente.
- **Bibliotecas custom:** É possível adicionar ficheiros `.jar` externos à pasta `/user_lib`, tornando-os disponíveis para snippets.

### 2.2 Sistemas Operativos Suportados

| SO | Suporte | Observações |
|----|---------|-------------|
| Windows 10 / 11 | Oficial e principal | Plataforma mais testada |
| Windows Server 2012+ | Oficial | Builds 139+ não suportam Windows 7/8 nem Server 2012 |
| macOS | Suportado | Distribuído como DMG; funciona via instalador drag-and-drop |
| Linux | Suportado (limitado) | Distribuído como ZIP sem installer; testado em Kubuntu/KDE Plasma; outros distros não garantidos |

> Para utilizadores Mac que precisem de correr MT4/MT5 localmente (para exportar/testar), é necessário Parallels, Boot Camp, ou VPS Windows.

Referências: [Instalação Mac/Linux](https://strategyquant.com/blog/how-to-install-strategyquant-x-on-mac-and-linux/) | [Requisitos de sistema](https://strategyquant.com/doc/strategyquant/system-requirements/)

### 2.3 Sistema de Plugins e Extensibilidade

- Toda a lógica de indicadores e sinais está implementada como **snippets Java**.
- O código-fonte de todos os indicadores nativos é visível e editável no Code Editor interno.
- É possível criar plugins completos como ficheiros `.jar` que adicionam novos módulos, tarefas personalizadas, ou funções de análise.
- A API interna do SQX permite aceder a databanks, estratégias, configurações, e resultados de forma programática.
- Documentação de extensão: [Extending SQX PDF](https://strategyquant.com/wp-content/uploads/2018/12/Extending_SQX.pdf) | [Introdução à programação](https://strategyquant.com/doc/programming-for-sq/introduction-2/)

---

## 3. Módulos do SQX — Referência Exaustiva

### 3.1 Builder (Motor de Geração)

**O que faz:** É o módulo central do SQX. Gera automaticamente estratégias de trading usando programação genética ou geração aleatória, combinando building blocks (indicadores, sinais, filtros, exits, money management) de formas novas.

**Modos de geração:**

| Modo | Descrição |
|------|-----------|
| Genetic Evolution | Modo principal. Cria gerações de estratégias, selecciona as melhores como "pais", cruza e muta para gerar filhos melhores. Converge para óptimos locais. |
| Random | Gera estratégias puramente ao acaso sem evolução. Útil para exploração ampla sem viés de convergência. |
| AlgoWizard Template | Usa um template criado no AlgoWizard como estrutura base; o Builder preenche os parâmetros geneticamente dentro desse template. |

**Principais separadores/menus:**

| Separador | Função |
|-----------|--------|
| General | Símbolo, timeframe, dados (período IS/OOS), tipo de ordem, precisão de backtest |
| Build | Selecção de building blocks a usar, estratégia de build (genetic/random), número de estratégias alvo |
| Filters | Filtros mínimos de qualidade (ex: Profit Factor > 1.3, Drawdown < 20%) aplicados durante a geração |
| Cross Checks | Testes de robustez automáticos aplicados após geração (ver secção 3.5) |
| Ranking | Função de ranking personalizada para ordenar estratégias geradas |
| Money Management | Métodos de MM a usar durante a geração |
| Time | Filtros de tempo/sessão/dia |

**Inputs:** Dados históricos (via QDM), bloco de building blocks seleccionados, parâmetros do algoritmo genético, filtros mínimos.
**Outputs:** Databank de estratégias (ficheiros `.sqx`) classificadas pela função de ranking.

**Quando usar:** Quando se quer descobrir novas estratégias a partir de zero sem ideias prévias, ou quando se quer explorar sistematicamente combinações de indicadores.

**Limitações:** A geração pode convergir em estratégias sobreajustadas se os filtros forem muito permissivos; gerar em IS muito curto aumenta o risco de overfitting.

Referências: [Builder doc](https://strategyquant.com/doc/strategyquant/builder/)

---

### 3.2 AlgoWizard

**O que faz:** Editor visual de estratégias que permite ao utilizador definir manualmente a lógica de entrada/saída sem programar. Ao contrário do Builder (que gera aleatoriamente), o AlgoWizard transforma ideias de trading específicas do utilizador em algoritmos.

**Histórico:**
- Existiu brevemente como aplicação standalone; actualmente está integrado no SQX.
- Totalmente reescrito no Build 136 (Set. 2023) para melhor performance e múltiplos ficheiros abertos em simultâneo.
- Nova reescrita completa no Build 143 (Jan. 2026) com tecnologia mais moderna e integração de IA.

**Funcionalidades principais:**

| Funcionalidade | Detalhe |
|----------------|---------|
| Drag-and-drop de condições | Arrastar indicadores, sinais e acções para uma estrutura visual |
| Dropdowns de indicadores | Selecção de RSI, ADX, Médias Móveis, MACD, etc. sem código |
| Random Groups | Grupos de condições onde o SQX pode variar quais estão activas |
| Custom Blocks | Integração de blocos personalizados criados no Code Editor |
| Template Mode | Define a estrutura da estratégia para uso posterior no Builder |
| Modo IA (Build 143) | Escreve uma ideia de estratégia em texto e gera a estratégia automaticamente; pode carregar estratégias existentes e pedir à IA melhorias |
| Export directo | Exporta a estratégia para MQL4/MQL5/EasyLanguage sem passar pelo Builder |

**Inputs:** Ideias de trading do utilizador, building blocks disponíveis.
**Outputs:** Ficheiro de estratégia `.sqx` ou template para uso no Builder.

**Quando usar:** Quando se tem uma hipótese específica (ex: "RSI em sobrevenda com confirmação de SMA200") e se quer testá-la sem gerar às cegas; ou para codificar estratégias manuais existentes.

**Limitações:** Estratégias altamente complexas com lógica condicional avançada podem ser difíceis de representar visualmente.

Referências: [AlgoWizard doc](https://strategyquant.com/forum/topic/algowizard-documentation/) | [Build 143](https://strategyquant.com/blog/strategyquant-build-143-ai-that-builds-your-trading-strategies/)

---

### 3.3 Optimizer

**O que faz:** Optimiza os parâmetros numéricos de uma estratégia existente para encontrar combinações de parâmetros com melhor desempenho. Distinto do Builder: o Optimizer não cria nova lógica, apenas afina valores numéricos.

**Métodos disponíveis:**

| Método | Descrição |
|--------|-----------|
| Genetic Optimization | Usa algoritmo genético para navegar o espaço de parâmetros eficientemente |
| Brute Force | Testa todas as combinações possíveis (exaustivo; lento para muitos parâmetros) |
| Optimization Profile | Combina optimização com System Parameter Permutation para validação simultânea |

**Principais usos:**
- Refinar parâmetros de estratégias geradas pelo Builder antes de robustness tests.
- Calcular Optimization Profile para input no SPP test.
- Optimizar estratégias criadas no AlgoWizard.

**Suporte a StockPicker:** Build 139+ adicionou suporte para optimização de estratégias StockPicker no Optimizer.

**Inputs:** Estratégia `.sqx`, intervalos de parâmetros a optimizar, função de fitness.
**Outputs:** Estratégia com parâmetros optimizados; relatório de optimization landscape.

**Limitações:** Optimização excessiva leva a overfitting; recomenda-se usar SPP imediatamente após para verificar robustez dos parâmetros encontrados.

---

### 3.4 Retester / Backtester

**O que faz:** Re-testa estratégias existentes em diferentes condições: outros símbolos, outros períodos, maior precisão de dados (tick vs. minuto), diferentes spreads/slippage. É o módulo central do pipeline de validação pós-geração.

**Modos de retest:**

| Modo | Descrição |
|------|-----------|
| Retest on same data | Re-testa com configurações alteradas (ex: maior precisão de tick) |
| Retest on different symbol | Verifica se a estratégia tem edge genérico ou é específica do símbolo |
| Retest on different timeframe | Testa a estratégia noutros timeframes para avaliar generalização |
| Retest with higher precision | Passa de "selected timeframe" para minuto ou tick real |
| Retest on OOS data | Aplica a estratégia à porção out-of-sample que não foi usada na geração |

**Pipeline típico de utilização:**
1. Builder gera centenas de estratégias em dados IS.
2. Retester aplica filtros adicionais (OOS, outros símbolos, maior precisão).
3. As estratégias que sobrevivem passam para robustness tests.

**Inputs:** Databank de estratégias, dados de retest, configurações de símbolo/timeframe.
**Outputs:** Databank filtrado com resultados de retest.

**Limitações:** Retest em muitos símbolos é computacionalmente intensivo; RAM é o principal bottleneck.

---

### 3.5 Robustness Tests

**O que faz:** Conjunto de testes estatísticos que avaliam se uma estratégia é genuinamente robusta ou se é apenas overfitting aos dados históricos.

#### Tipos de testes disponíveis

**Monte Carlo — Trade Manipulation:**
- Reordena as trades existentes aleatoriamente.
- Omite uma percentagem aleatória de trades.
- Muito rápido (não requer novos backtests); trabalha com as trades do backtest principal.
- Objectivo: verificar se a equity curve depende criticamente da ordem das trades.

**Monte Carlo — Retest Methods (9+ tipos de simulação):**
- Variações aleatórias de spread, slippage, parâmetros da estratégia, ou dados históricos.
- Cada simulação requer um backtest completo; mais lento mas mais profundo.
- Tipos incluem: random spread, random slippage, random parameters, random trade start, randomize history data, entre outros.

**System Parameter Permutation (SPP):**
- Testa TODAS as combinações possíveis de parâmetros via optimização exaustiva.
- Calcula valores medianos para cada métrica (Net Profit mediano, Drawdown mediano, etc.).
- Se a performance colapsa fora do ponto óptimo, a estratégia é curve-fitted.
- Recomendado para estratégias com 2–3 parâmetros configuráveis; impraticável com muitos parâmetros.
- Referência: [SPP doc](https://strategyquant.com/doc/strategyquant/optimization-profile-system-parameter-permutation-strategyquant/)

**Walk-Forward (como cross-check):**
- Pode ser aplicado como cross-check automático durante a geração no Builder.
- Divide os dados em IS e OOS, optimiza em IS, valida em OOS, repete em janelas.

**Retest on Additional Markets:**
- Testa a estratégia noutros símbolos ou timeframes.
- Estratégias que falham em todos os outros mercados são filtradas.

**Higher Precision Retest:**
- Re-testa com dados de tick real em vez de "selected timeframe" mais rápido.
- Confirma que a estratégia não depende de artefactos de modelação de baixa qualidade.

**OOS/IS Ratio Filter:**
- Ratio que expressa o grau de deterioração da estratégia no período out-of-sample vs. in-sample.
- Configurável como critério de aceitação/rejeição automática.

**Cross Checks Automáticos:**
- Podem ser configurados para correr automaticamente após cada estratégia gerada no Builder.
- Permitem uma filtragem em tempo real durante a geração, poupando tempo de pipeline posterior.
- Referência: [Cross Checks doc](https://strategyquant.com/doc/strategyquant/cross-checks-automated-strategy-robustness-tests/)

---

### 3.6 Walk-Forward Analyzer (WFA / WFM)

**O que faz:** Divide os dados históricos em múltiplas janelas IS/OOS sequenciais, optimiza em cada janela IS, valida em OOS, e agrega os resultados. É o teste de robustez mais credível para estratégias que beneficiam de re-optimização periódica.

**Tipos de Walk-Forward:**

| Tipo | Descrição |
|------|-----------|
| Rolling WF | Janela IS desliza progressivamente; cada janela OOS é independente |
| Anchored WF | Janela IS começa sempre no mesmo ponto inicial e cresce; OOS avança |
| Walk-Forward Matrix (WFM) | Testa dezenas de combinações de tamanhos IS/OOS em simultâneo para encontrar qual o tamanho de janela mais robusto |

**Walk-Forward Matrix:**
- Feature diferenciadora do SQX vs. concorrentes.
- Executa múltiplos WF com diferentes IS e OOS lengths e apresenta os resultados numa matriz.
- Estratégias que são consistentes através de muitas combinações de janelas são mais robustas.
- Permite identificar se uma estratégia é robusta a uma amplitude de janelas ou apenas a uma configuração específica.

**Robustness Score:**
- Totalmente personalizável: o utilizador define as condições e os limiares mínimos.
- Um threshold principal determina quantos scores têm de passar para que o resultado WF seja considerado bem-sucedido.

**Interpretação:**
- Se a performance em OOS é pior que o backtest original não-optimizado → sinal de possível overfitting.
- Se a performance melhora com re-optimização → estratégia é robusta o suficiente para se beneficiar de actualizações periódicas dos parâmetros.

Referência: [Walk-Forward doc](https://strategyquant.com/doc/strategyquant/walk-forward-optimization/)

---

### 3.7 Portfolio Builder / Portfolio Composer

#### Portfolio Master (desde Build 138)

**O que faz:** Encontra automaticamente o portfólio óptimo de estratégias não correlacionadas a partir de um databank.

**Funcionalidades:**
- Correlação entre estratégias: configurável por P&L, trades abertas/fechadas, por hora/dia/semana/mês.
- Função de ranking do portfólio: customizável (Net Profit simples, Return/Drawdown ratio, ou função complexa via snippet).
- Modelo de Markowitz Efficient Frontier para calcular pesos óptimos.
- Filtros de sobreposição de trades (overlapping trades filter, adicionado no build 141).
- Configuração de Money Management por portfólio.
- Máximo de estratégias no portfólio configurável; limite de correlação configurável.
- Referência: [Portfolio Master doc](https://strategyquant.com/quantanalyzer/portfolio-master)

#### Portfolio Composer (desde Build 141)

**O que faz:** Módulo mais recente e mais avançado. Simula um portfólio de estratégias com o objectivo de encontrar a composição óptima.

**Funcionalidades adicionais vs. Portfolio Master:**
- Cálculo automático de pesos (Build 142).
- Simulação mais granular da performance combinada.
- Permite ajustar alocações e ver o impacto em tempo real.

**Quando usar:** Depois de gerar e filtrar um conjunto de estratégias robustas individualmente, usar o Portfolio Master/Composer para construir um portfólio diversificado com correlação mínima entre estratégias.

**Limitações:** A optimização do portfólio tem os mesmos riscos de overfitting que a optimização de estratégias individuais; um portfólio "óptimo" no histórico pode não ser óptimo no futuro.

---

### 3.8 QuantAnalyzer

**O que faz:** Ferramenta separada (mas integrada no ecossistema SQX) para análise profunda de estratégias, backtests, ou resultados de trading real. Pode importar resultados de MT4, MT5, TradeStation, e outros formatos.

**Versões:**

| Versão | Preço | Limitações |
|--------|-------|------------|
| Free | Gratuito | Money Management: 30% das trades; Equity Control: 30% das trades; Portfolio Master: máx. 4 estratégias; Compare Results: máx. 50 trades |
| Pro | Pago (separado do SQX) | Sem limitações; incluído em alguns pacotes SQX |

**Funcionalidades principais:**

| Feature | Descrição |
|---------|-----------|
| Análise de equity curve | Gráficos detalhados, breakdown por dia/mês/ano |
| Money Management Simulator | Testa e compara múltiplos métodos de MM e escolhe o melhor |
| Monte Carlo | Simula variações aleatórias de trades para testar robustez da equity curve |
| What-If simulations | Simula cenários hipotéticos (ex: "e se tivesse saltado as 20 piores trades?") |
| Equity Control | Simula estratégias de controlo baseadas na equity curve (ex: parar quando drawdown excede X%) |
| Portfolio Master | Versão própria do Portfolio Master para portfólios de estratégias importadas |
| Formatos suportados | MT4, MT5, TradeStation, MultiCharts, NinjaTrader, FXBlue, Myfxbook, CSV genérico |
| Snippets | Extensível com snippets Java para novas análises, tipos de MM, funções estatísticas |

Referências: [QuantAnalyzer](https://strategyquant.com/quantanalyzer/) | [Formatos suportados](https://strategyquant.com/doc/quantanalyzer/formats-supported-in-quantanalyzer/)

---

### 3.9 QuantDataManager (QDM)

**O que faz:** Ferramenta separada para download, gestão, análise de qualidade, e exportação de dados históricos. É a fonte de dados para o SQX e para backtests externos.

**Versões:**

| Versão | Disponibilidade |
|--------|----------------|
| Free | Funcionalidade básica de download e conversão |
| Pro | Dados verificados, mais fontes, análise de qualidade avançada |

**Fontes de dados suportadas:**

| Fonte | Tipo | Mercados | Observações |
|-------|------|----------|-------------|
| Dukascopy | Tick + Minuto | Forex, Metais | Gratuito, alta qualidade; recomendado para Forex e XAUUSD/XAGUSD |
| Yahoo Finance | Diário | Acções, ETFs, índices | Gratuito; adequado para estratégias de longo prazo |
| Crypto exchanges (verificar) | Tick/Minuto | Criptomoedas | **(verificar fontes exactas em 2026)** |
| MT4/MT5 History | Minuto | Qualquer broker | Importação directa do broker; qualidade depende do broker |
| CSV genérico | Qualquer | Qualquer | Importer flexível para qualquer formato de texto/CSV |
| Broker-specific | Variável | Variável | Perfis de broker (desde Build 141) com spreads e custos reais |

**Funcionalidades de qualidade:**
- Análise de gaps, spikes, e candles incorrectas nos dados.
- Dados QDM Pro são "verificados" — idênticos ao fornecedor original (ex: Dukascopy).
- Dados em UTC; necessário clonar para o fuso horário da plataforma de trading alvo.

**CLI (Command Line Interface):**
- QDM tem interface de linha de comandos para automação de downloads e gestão de dados.
- Comandos disponíveis: `-databank`, entre outros. Referência: [CLI doc](https://strategyquant.com/doc/quantdatamanager/quant-data-manager-command-line-interface-help/)

Referências: [QDM](https://strategyquant.com/quantdatamanager/) | [Dados históricos](https://strategyquant.com/blog/historical-data-sources-quality-data-means-quality-backtest/)

---

### 3.10 Custom Snippets / Code Editor

**O que faz:** Editor de código integrado no SQX que permite visualizar e modificar o código Java de qualquer indicador ou bloco existente, e criar novos blocos personalizados.

**Funcionalidades:**

| Feature | Detalhe |
|---------|---------|
| Visualizar código-fonte | Todo o código dos indicadores nativos é visível |
| Editar indicadores existentes | Modificar comportamento de indicadores nativos |
| Criar novos indicadores/sinais | Novos blocos Java disponibilizados no Builder e AlgoWizard |
| Criar condições personalizadas | Custom conditions com lógica arbitrária |
| Custom blocks | Blocos que encapsulam lógica complexa reutilizável |
| Comparação blocks (Build 142) | Blocos para verificar se um indicador está acima/abaixo/a cruzar a sua MA |
| Snippet system | Ficheiros Java organizados hierarquicamente em categorias |

**Linguagem:** Java (com acesso à API interna do SQX).

**Onde encontrar exemplos:** [Codebase SQX](https://strategyquant.com/codebase/) — repositório oficial de snippets e blocos partilhados pela comunidade.

**JAR libraries externas:**
- Ficheiros `.jar` externos podem ser colocados em `/user_lib`.
- Permitem usar bibliotecas Java de terceiros nos snippets.
- Referência: [Custom JAR libraries](https://strategyquant.com/doc/programming-for-sq/using-custom-jar-libraries/)

---

### 3.11 Project / Databank

**O que faz:** Sistema de armazenamento e organização de estratégias geradas e testadas.

**Conceitos-chave:**

| Conceito | Definição |
|----------|-----------|
| Databank | "Base de dados" onde as tarefas guardam/lêem estratégias; cada módulo tem o seu próprio databank |
| Project | Conjunto de tarefas organizadas e os seus databanks associados |
| Estratégia (.sqx) | Ficheiro que contém a lógica completa, parâmetros, e resultados de uma estratégia |

**Estrutura:**
- Cada módulo (Builder, Retester, Optimizer) tem os seus próprios databanks independentes.
- Um projecto pode ter mais de um databank por módulo.
- As tarefas podem ser configuradas para usar um databank como fonte (leitura) e outro como destino (escrita).

**Ficheiros:**
- Estratégias guardadas como `.sqx` (formato XML interno).
- Referência para leitura programática de XML de estratégias: [Codebase XML](https://strategyquant.com/codebase/reading-strategy-settings-variables-rules-and-building-blocks-in-few-easy-step-using-xml/)

---

### 3.12 Task Scheduler / Custom Projects

**O que faz:** Sistema de automação que permite criar pipelines de desenvolvimento de estratégias que correm de forma autónoma, encadeando tarefas (Build → Retest → Robustness → Portfolio) sem intervenção manual.

**Conceitos:**
- Um projecto consiste em tarefas — acções separadas executadas sequencialmente.
- Cada tarefa lê de um databank de origem e escreve para um databank de destino.
- Os workflows podem correr de forma autónoma durante horas ou dias.

**Casos de uso típicos:**
1. Builder corre 12h durante a noite gerando estratégias.
2. Retester aplica filtros OOS automáticos nas estratégias geradas.
3. Robustness tests filtram as que passam.
4. Portfolio Master constrói o portfólio final.
5. Tudo automatizado sem intervenção.

**Exemplos de plugins disponíveis:**
- [Example plugin - complete custom project task](https://strategyquant.com/doc/programming-for-sq/example-plugin-a-complete-custom-project-task/)

**Referências:** [Databanks](https://strategyquant.com/doc/strategyquant/databank/) | [Custom Projects](https://strategyquant.com/doc/strategyquant/introduction-to-custom-projects/)

---

### 3.13 StockPicker Engine

**O que faz:** Motor especializado para geração de estratégias que operam sobre universos alargados de acções (ex: todas as acções do S&P 500 ou Russell 2000). As estratégias rank e seleccionam acções com base em critérios definidos.

**Diferenças vs. estratégias tradicionais:**
- Não é "entra em AAPL quando RSI < 30" — é "de todas as acções do universo, compra as top N que satisfazem os critérios de ranking".
- Suporta universos de 500–2.000+ acções em simultâneo.
- Declarado pela StrategyQuant como "the world's first and only platform" com geração automática deste tipo de estratégia **(verificar em 2026)**.

**Melhorias progressivas:**
- Build 137: Final StockPicker engine ready for live trading.
- Build 138+: Open DD calculation para estratégias StockPicker.
- Build 139+: Suporte para optimização de estratégias StockPicker no Optimizer.
- Build 143: Robustness cross-checks para o AC engine (StockPicker/Single Asset).

Referência: [StockPicker intro](https://strategyquant.com/blog/stockpicker-introduction-of-a-new-engine-in-strategyquant-x/)

---

## 4. Sistema de Building Blocks

### 4.1 O que São

Building blocks são os componentes atómicos que o Builder combina para criar regras e acções de trading. Cada bloco é implementado como um snippet Java. O utilizador pode ver e editar o código-fonte de qualquer bloco.

O painel de building blocks está dividido em três sub-secções:
- **Signals:** Blocos de sinal (condições de entrada/saída)
- **Indicators:** Indicadores e price ranges
- **Stop/Limit Entry Blocks:** Preços de entrada para ordens stop/limit

### 4.2 Categorias de Blocos

| Categoria | Exemplos |
|-----------|---------|
| Trend Indicators | Moving Averages (SMA, EMA, WMA, DEMA, TEMA), ADX, Parabolic SAR, Ichimoku |
| Oscillators | RSI, Stochastic, CCI, Williams %R, MACD, MFI |
| Volatility | ATR, Bollinger Bands, Keltner Channel, True Range |
| Volume | OBV, Chaikin MF, Force Index, VWAP (adicionado Build 142) |
| Price Action | Candle patterns, Price comparison, High/Low levels |
| Custom Conditions | Blocos definidos pelo utilizador via Code Editor |
| Money Management | Fixed lot, % risk, ATR-based (Build 143), equity curve |
| Exits | Fixed SL/TP, ATR-based SL/TP, trailing stop, time-based exit |
| Time Filters | Sessão horária, dia da semana, news filter **(verificar disponibilidade nativa)** |
| Multi-timeframe | Sinais de outros timeframes como filtros |
| Fuzzy Logic | Condições com threshold de percentagem (ex: 3 de 4 condições verdadeiras = sinal válido) |

### 4.3 Contagem de Blocos

O número exacto de blocos nativos não está publicamente documentado num único local. Indicações da comunidade:
- Bloco de Build 136: 54 novos custom blocks adicionados; 40+ custom blocks pré-configurados disponíveis no Codebase.
- O número total de blocos nativos (todos os indicadores + sinais + exits) é substancialmente maior — estimativa de 200+ **(verificar)**.
- O Codebase oficial (strategyquant.com/codebase/) tem 18+ páginas de entradas comunitárias.

### 4.4 Blocos Mais Usados (Top Aproximado)

| Bloco | Função |
|-------|--------|
| RSI (Relative Strength Index) | Oscilador de momentum; sobrevenda/sobrecompra |
| SMA / EMA | Médias móveis para trend-following e filtros de tendência |
| ATR (Average True Range) | Volatilidade; base para SL/TP dinâmicos |
| MACD | Divergência/convergência de médias; sinal de reversão |
| Bollinger Bands | Volatilidade e breakouts |
| ADX | Força de tendência; filtra mercados sem tendência |
| Stochastic | Oscilador de momentum |
| CCI (Commodity Channel Index) | Oscilador de preço relativo |
| Parabolic SAR | Trailing stop dinâmico |
| Price Channel | High/Low de N períodos |
| Candle Patterns | Engulfing, Doji, etc. |
| VWAP | Volume Weighted Average Price (Build 142) |
| Higher Timeframe Filter | Usa sinal de H4/D1 para filtrar entradas em H1 |
| Time of Day Filter | Restringe trading a sessões específicas |
| Fixed SL/TP | Stop loss e take profit em pips/pontos fixos |
| ATR-based SL/TP | SL/TP dinâmicos proporcionais à volatilidade actual |
| Trailing Stop | Stop que segue o preço |
| Bar Count Exit | Sai após N barras |
| Max Trade Duration | Limita tempo máximo de posição aberta |
| OBV | On-Balance Volume |
| Williams %R | Oscilador de momentum |
| MFI (Money Flow Index) | Combina preço e volume |
| Consecutive Blocks | Condições em barras consecutivas (custom pattern) |
| Is Rising / Is Falling | Sinal de direcção de indicador (blocos custom populares) |
| Comparison Blocks | Compara indicador com a sua própria MA (Build 142) |
| Fuzzy Signal | Bloco de lógica fuzzy para sinais com threshold de % |

### 4.5 Criação de Custom Blocks

**Linguagem:** Java (JDK compatível com o runtime incluído no SQX).
**Ferramenta:** Code Editor integrado no SQX.
**Workflow:**
1. Abrir Code Editor.
2. Criar novo snippet ou duplicar um existente.
3. Implementar a lógica em Java, usando a API interna do SQX.
4. Guardar — o bloco fica disponível no Builder e AlgoWizard.

**Recursos:**
- Código-fonte de todos os blocos nativos visível como exemplo.
- [Guia de adição de indicadores e sinais](https://strategyquant.com/doc/programming-for-sq/adding-indicators-and-signals/)
- [Guia de criação de custom blocks](https://strategyquant.com/doc/strategyquant/custom-blocks/)

### 4.6 Onde Obter Blocos Adicionais

| Fonte | URL | Tipo |
|-------|-----|------|
| Codebase oficial | strategyquant.com/codebase/ | Oficial + comunidade |
| Fórum oficial (partilhas) | strategyquant.com/forum/ | Comunidade |
| No Nonsense Trader | nononsensetrader.com | Terceiros (pago/gratuito) |
| StatOasis | statoasis.com | Terceiros (pago) |
| Quantified Models | quantifiedmodels.com | Terceiros (pago) |

---

## 5. Linguagens e Código

### 5.1 Linguagem Interna (Snippets)

- **Java.** Todo o motor, todos os indicadores, todos os building blocks são Java.
- Custom snippets devem ser escritos em Java.
- Bibliotecas externas `.jar` podem ser adicionadas em `/user_lib`.

### 5.2 Linguagens de Exportação

| Plataforma | Linguagem Exportada | Notas |
|------------|--------------------|----- |
| MetaTrader 4 | MQL4 | Mais testado e estável; principal target da comunidade |
| MetaTrader 5 | MQL5 | Totalmente suportado; ligeiras diferenças de modelação vs. MT4 |
| TradeStation | EasyLanguage | Suportado; menos testado que MT4/5 |
| MultiCharts | PowerLanguage (compatível EasyLanguage) | Suportado |
| cTrader | cAlgo (C#) | Suportado |
| NinjaTrader | **(verificar)** | Mencionado em alguns contextos; suporte pode variar por versão |
| JForex (Dukascopy) | Java | **(verificar disponibilidade em Build 143)** |
| Código genérico | C# / Java | Código genérico para integração personalizada |

**Qualidade dos exporters:**
- MT4 e MT5: mais testados, mais fiáveis, maior adopção na comunidade.
- EasyLanguage (TradeStation/MultiCharts): funcional mas com menos utilizadores a validar.
- cAlgo: funcional; diferenças no modelo de execução podem causar discrepâncias.
- Discrepâncias entre backtest interno do SQX e plataforma externa são o principal problema reportado pelos utilizadores.

**Código exportado é legível:** Não é obfuscado. O trader pode rever, auditar, e modificar o código exportado directamente na plataforma alvo.

### 5.3 API Interna do SQX para Developers

- Disponível via Java; documentada parcialmente no [Guia de Programação](https://strategyquant.com/doc/programming-for-sq/).
- Permite: acesso a databanks, leitura/escrita de estratégias, criação de tarefas personalizadas, adição de métricas, criação de módulos completos.
- Referência PDF: [Extending SQX](https://strategyquant.com/wp-content/uploads/2018/12/Extending_SQX.pdf)

### 5.4 Backtesting Engines Externos

O SQX tem motor de backtesting interno. Para validação cross-platform, suporta integração com:
- MetaTrader 4 / 5 (backtesting externo)
- TradeStation
- NinjaTrader

Referência: [Backtesting engines](https://strategyquant.com/doc/strategyquant/backtesting-engines-metatrader-4metatrader-5-tradestation-%C2%B7-ninjatrader/)

---

## 6. Algoritmos de Geração e Optimização

### 6.1 Algoritmo Genético

O motor principal do Builder. Funciona por gerações de estratégias:

**Ciclo de vida de uma geração:**
1. **Inicialização:** Cria população inicial de estratégias aleatórias.
2. **Avaliação (Fitness):** Cada estratégia é backtestada; atribui-se uma pontuação de fitness com base na função de ranking configurada.
3. **Selecção:** As melhores estratégias ("pais") são seleccionadas para reprodução.
4. **Cruzamento (Crossover):** Partes de dois pais são combinadas para criar "filhos".
5. **Mutação:** Algumas regras dos filhos são alteradas aleatoriamente.
6. **Substituição:** A nova geração substitui parte da anterior.
7. **Repetição:** O processo itera até atingir o número de estratégias alvo ou o tempo limite.

**Parâmetros configuráveis:**

| Parâmetro | Descrição | Recomendações |
|-----------|-----------|---------------|
| Population Size | Número de estratégias por ilha por geração | 10–30 para exploração; 50–100 para refinamento |
| Islands | Populações paralelas independentes | 1–2 para refinamento; 3–10 para diversidade |
| Crossover Rate | Probabilidade de troca de blocos entre pais | 0.5–0.7 para exploração; 0.8–0.9 para refinamento |
| Mutation Rate | Probabilidade de alterar uma regra aleatoriamente | 0.05–0.1 para exploração; 0.01–0.05 para refinamento |
| Migration | Número de estratégias que migram entre ilhas | 1–5% do tamanho da população; evitar migração excessiva |

**Ilhas (Islands):**
- Populações independentes que evoluem em paralelo.
- Migração periódica de estratégias entre ilhas evita convergência prematura.
- Total de estratégias = número de ilhas × população por ilha.
- Mais ilhas = mais diversidade; mais lento mas menos tendência para atingir óptimos locais.

### 6.2 Geração Aleatória (Random)

- Gera estratégias sem pressão evolutiva.
- Cada estratégia é uma combinação aleatória de blocos dos seleccionados.
- Útil para exploração ampla do espaço de estratégias sem viés.
- Mais lento para encontrar estratégias de qualidade vs. genetic; melhor para descoberta de diversidade.

### 6.3 Optimização (no Optimizer)

| Método | Como funciona | Quando usar |
|--------|---------------|-------------|
| Genetic | Evolui parâmetros como o Builder evolui blocos | Espaços de parâmetros grandes; rápido |
| Brute Force | Testa todas as combinações numa grelha | Poucos parâmetros; garante óptimo global |
| Optimization Profile | Gera o landscape completo de optimização para uso no SPP | Validação de robustez pós-optimização |

### 6.4 Fuzzy Logic

- Feature que permite criar estratégias onde as condições de sinal não precisam de ser 100% verdadeiras.
- Configura-se um threshold de percentagem (ex: 70% das condições têm de ser verdadeiras).
- Em prática funciona como "votação": a maioria das condições na direcção correcta determina o sinal.
- Útil com sinais compostos de muitas sub-condições; não faz sentido com apenas 2–3 condições.
- Abre novas possibilidades de combinação não possíveis com lógica AND/OR pura.

### 6.5 Multi-Objective Optimization (Pareto)

- O SQX suporta funções de ranking compostas que balanceiam múltiplas métricas.
- Não existe um "Pareto Front" explícito como interface separada **(verificar)**, mas a função de ranking customizável permite criar trade-offs semelhantes (ex: maximizar Sharpe penalizando drawdown).
- Referência: [Ranking](https://strategyquant.com/doc/strategyquant/builder/)

---

## 7. Métricas e Estatísticas

### 7.1 Métricas de Performance Disponíveis

O SQX reporta uma lista extensa de métricas. A lista a seguir é baseada em documentação disponível e no QuantAnalyzer **(marcar como verificar para completude exaustiva)**:

| Categoria | Métricas |
|-----------|---------|
| Rentabilidade | Net Profit, Gross Profit, Gross Loss, Profit Factor, Annual Net Profit, Annual Return % |
| Drawdown | Max Drawdown (absoluto), Max Drawdown %, Max Relative Drawdown %, Open DD **(StockPicker, Build 138)** |
| Risco-Ajustado | Sharpe Ratio, Sortino Ratio, Calmar Ratio, Recovery Factor, SQN (System Quality Number) |
| Consistência | R-Squared (ajuste da equity curve a uma linha recta), K-Ratio (variação do crescimento da equity curve), Average Win/Loss |
| Trades | Total Trades, Win Rate %, Average Trade (pips/pontos), Average Win, Average Loss, Largest Win, Largest Loss |
| Temporais | Average Trade Duration, Longest Win Streak, Longest Loss Streak, Average Bars in Trade |
| OOS/IS | OOS Net Profit, OOS Profit Factor, OOS/IS Ratio (deterioração OOS vs IS) |
| WFA | WF Efficiency (performance OOS como percentagem da IS), WF Robustness Score |
| SPP | Median Net Profit, Median Drawdown, Median Sharpe (calculados pelo SPP) |
| Monte Carlo | MC Percentiles (5th, 25th, 50th, 75th, 95th) para todas as métricas principais |

### 7.2 Ranking Customizável

- A função de ranking é escrita em Java (como snippet).
- Pode combinar qualquer número de métricas com pesos e penalizações.
- Exemplo simples: `NetProfit / MaxDrawdown` (Return-to-DD ratio).
- Exemplo avançado: combinação ponderada de Profit Factor, Sharpe, K-Ratio, com penalização por número de trades < 100.
- O ranking determina quais estratégias o Builder guarda no databank e em que ordem.

### 7.3 Filtros de Geração

Além do ranking, durante a geração podem ser configurados filtros mínimos obrigatórios (estratégias que não passam são descartadas imediatamente):
- Profit Factor mínimo
- Drawdown máximo (% ou absoluto)
- Número mínimo de trades
- Win Rate mínima
- Net Profit mínimo
- OOS/IS Ratio mínimo
- Outros parâmetros configuráveis via painel de Filters

---

## 8. Gestão de Risco e Money Management

### 8.1 Métodos de Money Management Disponíveis

| Método | Descrição | Observações |
|--------|-----------|-------------|
| Fixed Lot Size | Tamanho fixo em lotes para todas as trades | Mais simples; não escala com o saldo |
| Risk Fixed % of Equity | Arrisca X% da equity actual em cada trade | Recomendado para a maioria; escala com crescimento da conta; máx. 2–5% recomendado |
| Risk Fixed % of Balance | Como o anterior mas usa o saldo (não a equity com posições abertas) | Mais estável em estratégias com posições sobrepostas |
| Fixed Amount Risk | Arrisca um montante monetário fixo por trade | Útil para comparar estratégias com SL de diferentes tamanhos |
| ATR Risk-Based Sizing (Build 143) | Ajusta o tamanho da posição dinamicamente com base na volatilidade (ATR) | Novo em Build 143; melhora a consistência do risco em diferentes condições de mercado |
| Equity Curve Control | Activa/desactiva o trading com base no estado actual da equity curve | Disponível principalmente no QuantAnalyzer; **(verificar integração nativa no SQX)** |
| Simple Martingale | Aumenta o tamanho por multiplicador após cada perda; reset no ganho | Disponível mas não recomendado para uso sistemático |
| Anti-Martingale | Aumenta após ganhos; reduz após perdas (ex: Risk % of Equity é naturalmente anti-martingale) | Não existe como bloco separado; obtido via % of Equity |

### 8.2 Tipos de Stop Loss e Take Profit

| Tipo | Descrição |
|------|-----------|
| Fixed pips/points | SL/TP fixo em número de pips ou pontos |
| ATR-based | SL/TP como múltiplo do ATR do período actual |
| Indicator-based | SL/TP definido pelo valor de um indicador (ex: Parabolic SAR, Bollinger Band) |
| Trailing Stop | Stop que segue o preço a uma distância fixa |
| ATR Trailing Stop | Trailing stop com distância proporcional ao ATR |
| Time-based exit | Sai após N barras ou após um tempo definido |
| No SL/TP | Estratégias sem SL/TP (possível mas não recomendado para robustez) |

### 8.3 Filtros de Tempo e Sessão

| Filtro | Descrição |
|--------|-----------|
| Session filter | Restringe trading a sessões (Londres, Nova York, Asiática) |
| Day of week filter | Exclui dias específicos (ex: sem trading à sexta-feira) |
| Hour of day filter | Permite trading apenas em horas específicas |
| News filter | **(verificar disponibilidade nativa em Build 143)** |

---

## 9. Integração de Dados

### 9.1 Tick Data vs. Minute Data

| Tipo | Precisão | Velocidade | Quando Usar |
|------|---------|-----------|-------------|
| Real tick data | Máxima (99%+ modeling quality) | Muito lento | Validação final de estratégias candidatas; estratégias sensíveis ao spread/slippage |
| Minute data | Alta (~90%) | Moderado | Geração principal; bom equilíbrio velocidade/precisão |
| Selected timeframe (OHLC) | Básica | Muito rápido | Exploração inicial; geração em massa; menos adequado para validação |

**Recomendação prática:** Gerar em "selected timeframe" para velocidade; revalidar as melhores em tick data antes de exportar.

### 9.2 Simulação de Custos Realistas

- Spreads configuráveis por símbolo (fixo ou variável).
- Slippage configurável.
- Comissões configuráveis (importante para futuros e acções).
- Broker Profiles (desde Build 141): perfis pré-definidos para os brokers mais comuns com spreads reais; permite simular condições de trading realistas.
- Referência: [Broker Profiles](https://strategyquant.com/doc/strategyquant/broker-profiles/)

### 9.3 Importação de Dados Externos

- QDM como ferramenta principal de gestão de dados.
- Exportação de dados QDM para MT5: [Tutorial](https://strategyquant.com/doc/quantdatamanager/how-to-import-data-to-metatrader-5/)
- Dados em UTC; clonar para o fuso correcto antes de usar.
- Discrepâncias entre dados de diferentes brokers são esperadas e documentadas: [Broker differences](https://strategyquant.com/blog/preparing-accurate-data-for-algo-trading-broker-data-feed-differences/)

---

## 10. Requisitos de Sistema

### 10.1 Hardware Recomendado

| Configuração | CPU | RAM | Armazenamento |
|--------------|-----|-----|---------------|
| Mínimo (viável) | Dual-core i3 | 8 GB | 256 GB SSD |
| Recomendado | i5/i7 8+ cores | 16–32 GB | 512 GB SSD |
| Ideal (geração intensiva) | i7/i9 16+ cores ou servidor | 32–64+ GB | 1 TB NVMe SSD |

**RAM é o principal bottleneck:**
- Com 8 GB, não é possível manter mais do que alguns milhares de estratégias em memória.
- Monte Carlo com "randomize history data" (30 anos de H1, 500 runs) pode requerer ~62 GB de RAM.
- Problema documentado: em certas builds (ex: build 130), a alocação de memória ficava bloqueada em ~10–11 GB mesmo com mais RAM disponível.

**CPU:**
- O algoritmo genético beneficia directamente de mais núcleos (paralelismo por ilhas).
- Mais núcleos = mais estratégias avaliadas por segundo.

**Disco:**
- SSD é fortemente recomendado (os databanks de estratégias podem atingir dezenas de GB).

Referências: [Memory Management](https://strategyquant.com/blog/efficient-memory-management-and-fixing-stability-issues-for-strategyquant-x-sqx/) | [Requisitos actualizados 2024](https://strategyquant.com/blog/computer-requirements-run-strategyquant/)

---

## 11. Licenciamento

### 11.1 Tiers de Licença

| Tier | Preço Indicativo (2025) | Inclui |
|------|------------------------|--------|
| Starter | ~$1.290 | Building blocks básicos; testes limitados; suporte e actualizações 1 ano |
| Professional | ~$1.490–$2.490 | Funcionalidades completas; robustness tests avançados; Optimizer; suporte e actualizações 1 ano |
| Ultimate | ~$2.900–$4.900 | Tudo do Professional + suporte e actualizações vitalícias + add-ons premium |

> **Nota:** Os preços variam com promoções e parceiros (ex: código StatOasis: ~23% desconto). Para preços actuais, consultar [strategyquant.com/pricing/](https://strategyquant.com/pricing/).

### 11.2 Modelo de Pagamento

| Opção | Descrição |
|-------|-----------|
| One-time (lifetime) | Pagamento único; actualizações e suporte incluídos por 1 ano (Starter/Pro) ou vitalícios (Ultimate) |
| 12 prestações mensais | Recebe a licença imediatamente; após 12 pagamentos, torna-se licença vitalícia; ~10% mais caro no total |
| Renovação de suporte | Depois do 1.º ano (Starter/Pro), pode renovar suporte e actualizações por ~$300/ano |

### 11.3 Activação e Hardware Lock

- **Hardware lock:** Cada licença está vinculada a um computador específico.
- **Política:** 1 licença = 1 computador.
- **Resets:** Se mudar de computador, pode fazer reset via dashboard da área de cliente (limite de 5 resets self-service); ilimitado via suporte.
- **Activação online:** Necessária uma vez aquando da instalação.
- **Modo offline:** Com licença Pro, possível verificar a licença online uma única vez e depois usar offline.
- **Trial gratuito:** 14 dias disponíveis com restrições de geração e exportação.

Referências: [Pricing](https://strategyquant.com/pricing/) | [Como escolher licença](https://strategyquant.com/blog/how-to-choose-the-right-license-and-payment-method-for-sqx-full/) | [FAQ](https://strategyquant.com/faq/)

---

## 12. Limitações e Bugs Conhecidos

### 12.1 Limitações Estruturais

| Limitação | Detalhe |
|-----------|---------|
| RAM bottleneck | Principal constrangimento de hardware; Monte Carlo com randomize history pode requerer 60+ GB |
| CPU-bound (não GPU) | O motor genético usa CPU; não existe suporte a aceleração GPU **(verificar se existe qualquer plano)** |
| Windows-centric | Apesar de Mac/Linux serem suportados, MT4/MT5 (para validação e live trading) são Windows; workflows completos requerem Windows em algum ponto |
| Max strategies em memória | Limitado pela RAM disponível; com 8 GB, dezenas de milhares de estratégias não são viáveis |
| Exporter discrepâncias | Estratégias backtestadas internamente podem ter resultados diferentes quando re-testadas na plataforma alvo (MT4/MT5); inerente à diferença de motores |
| Geração e execução separadas | Recomendado usar máquinas separadas para geração (workstation) e live trading (VPS) |
| Learning curve | Semanas a meses para dominar o workflow completo; interface considerada datada por alguns utilizadores |

### 12.2 Bugs Reportados Frequentemente (2024–2025)

| Bug / Problema | Detalhe | Workaround |
|----------------|---------|------------|
| Bloqueio de memória em ~10 GB | Builds anteriores (ex: 130) bloqueavam a alocação de RAM mesmo com mais disponível | Actualizar para builds mais recentes; configurar memória manualmente via script de arranque |
| Memory error em Monte Carlo intensivo | "Randomize history data" com muitos runs em dados longos esgota RAM | Reduzir número de runs MC ou usar conjuntos de dados mais curtos |
| "Out of memory" genérico | Reportado em databanks muito grandes ou runs longos | Aumentar RAM; usar [configuração de memória máxima](https://strategyquant.com/doc/strategyquant/starting-sq-with-more-memory/) |
| Resultados diferentes entre SQX e MT4/MT5 | Discrepância de modelação entre motor interno e plataforma externa | Usar dados de maior qualidade; validar sempre na plataforma alvo antes de live |
| Instabilidade na UI com múltiplos separadores | **(verificar frequência actual em Build 143)** | Fechar separadores desnecessários; reiniciar periodicamente |

Referências: [Memory Management](https://strategyquant.com/blog/efficient-memory-management-and-fixing-stability-issues-for-strategyquant-x-sqx/) | [Fórum: Run out of memory](https://strategyquant.com/forum/topic/run-out-of-memory/)

### 12.3 Workarounds da Comunidade

- **Geração em lotes:** Em vez de gerar 10.000 estratégias de uma vez, gerar 1.000 de cada vez e filtrar progressivamente.
- **Custom Projects automation:** Usar Task Scheduler para pipelines que correm de noite sem supervisão, liberando a máquina durante o dia.
- **Separar geração de validação:** Gerar em workstation local; validar e re-testar em VPS Linux dedicado.
- **Dados mais curtos para exploração:** Usar 5–10 anos de dados para geração inicial (mais rápido); validar os sobreviventes em 20+ anos.
- **Salvar databanks regularmente:** Backups frequentes de projecto para evitar perda em crash.
- **Aumentar memória via script de arranque:** Editar o script de arranque do SQX para alocaar explicitamente mais heap Java (`-Xmx`).

---

## 13. Comunidade e Ecossistema

### 13.1 Plataformas Oficiais

| Plataforma | URL | Descrição |
|------------|-----|-----------|
| Site principal | strategyquant.com | Documentação, blog, downloads, compra |
| Documentação | strategyquant.com/doc | Documentação técnica completa |
| Fórum oficial | strategyquant.com/forum/ | Suporte, partilha, discussões técnicas |
| Blog oficial | strategyquant.com/blog/ | Anúncios, tutoriais, casos de uso |
| Codebase | strategyquant.com/codebase/ | Repositório de snippets e custom blocks |
| Roadmap público | roadmap.strategyquant.com | Funcionalidades planeadas, votação da comunidade |
| Academia | sq.academy | Cursos oficiais e certificações |
| Telegram oficial | t.me/StrategyQuant | Canal de anúncios |
| Discord oficial | **(verificar link actual)** | Chat da comunidade; a empresa migrou para Discord em algum ponto |

### 13.2 StrategyQuant Academy (sq.academy)

| Curso | Instrutor | Preço |
|-------|-----------|-------|
| Creating Strategies Using Templates | Kornel Mazur | ~$250 |
| Algo Wizard Essentials | Kornel Mazur | ~$99 |
| VPS and Live Trading | Tomas Vanek | ~$99 |
| Strategy Provider | Tomas Vanek | ~$290 |
| StrategyQuant MasterClass (Bundle, 24h) | Zdenek Sydney Zanka | ~$390 |

### 13.3 Educadores e Influenciadores de Referência

| Nome / Site | Tipo | Contribuição |
|-------------|------|-------------|
| Tomas Nesnidal | Trader / escritor | Artigos sobre estratégias multi-timeframe com SQX; abordagem de usar TF curto para ideia base e TF maior como super-filtro; referenciado frequentemente no fórum |
| No Nonsense Trader (nononsensetrader.com) | Blog / produtos | Workflows SQX detalhados para múltiplos mercados (GBPJPY D1, XAUUSD H1, NQ H1, GBPUSD H1); validado pela equipa SQX de Praga |
| StatOasis (statoasis.com) | Blog / afiliado | Reviews detalhadas, guias de robustness testing, desconto de ~23% com código "StatOasis" |
| Quantified Models (quantifiedmodels.com) | Parceiro oficial | Cursos, formação, comunidade privada; parceiro estratégico SQX |
| Auto Trading Academy (autotradingacademy.com) | Formação | Cursos de SQX focados em dados históricos |
| Kornel Mazur | Instructor SQ Academy | Cursos oficiais de templates e AlgoWizard |
| Zdenek Sydney Zanka | Instructor SQ Academy | MasterClass de 24h |
| Tomas Vanek | Instructor SQ Academy | Cursos de VPS/live trading e Strategy Provider |

### 13.4 Fórum Oficial — Secções Principais

O fórum em strategyquant.com/forum/ inclui (verificar estrutura actual):
- General / Support (suporte técnico)
- Builder / Strategy Generation
- AlgoWizard
- Retester / Robustness
- Portfolio / QuantAnalyzer
- QuantDataManager
- Programming / Snippets / Custom Blocks
- Language-specific sections (Spanish, etc.)
- Comunidades regionais (Telegram groups mencionados no fórum)

### 13.5 Comunidades de Língua Não-Inglesa

- **Espanhol:** Grupo Telegram para utilizadores SQX de língua espanhola (mencionado no fórum).
- **Worldwide Telegram:** Grupo geral multi-língua disponível via fórum.
- Discord: migração para Discord foi anunciada como canal principal de chat em tempo real.

Referências: [Telegram SQX](https://t.me/StrategyQuant) | [Discord SQX forum topic](https://strategyquant.com/forum/topic/official-community-team-chat-on-discord-we-are-moving-to-discord/)

---

## 14. Outros Produtos e Parcerias

### 14.1 QuantAnalyzer (produto separado)

- Desenvolvido e distribuído pela StrategyQuant s.r.o.
- Pode ser usado de forma totalmente independente do SQX (importa resultados de MT4/MT5/TradeStation).
- Versão Free com limitações; versão Pro paga (incluída em alguns pacotes SQX Ultimate).
- Preços QuantAnalyzer: ver [pricing separado](https://strategyquant.com/quantanalyzer/pricing/).

### 14.2 QuantDataManager (produto separado)

- Distribuído como produto gratuito com funcionalidade básica; versão Pro paga.
- Pode ser usado independentemente do SQX para gestão de dados históricos.
- Integração nativa com SQX.

### 14.3 AlgoCloud (produto parceiro)

- Plataforma de trading automático em nuvem, focada em acções e ETFs dos EUA.
- Lançada publicamente em Novembro de 2023.
- Integração directa com SQX: estratégias geradas no SQX podem ser exportadas e importadas no AlgoCloud.
- Permite operar estratégias sem MT4/MT5, directamente na nuvem.
- Parceria com Darwinex Zero para operar sem capital próprio.
- Desenvolvimento de funcionalidades AI previstas para 2025.
- URL: algocloud.com

### 14.4 Quantfier

- Produto mencionado em contextos históricos **(verificar se ainda existe e qual o estado em 2026)**.

### 14.5 Parcerias com Brokers e Data Providers

- **Dukascopy:** Fonte primária de dados históricos gratuitos de alta qualidade (integração nativa no QDM).
- **Darwinex Zero:** Parceria com AlgoCloud para operar estratégias SQX sem capital próprio.
- **Broker Profiles (Build 141):** Perfis pré-definidos para brokers comuns incluídos no SQX.
- Parcerias regionais com educadores: Quantified Models (verificar outros parceiros no [partner page](https://strategyquant.com/partner/)).

### 14.6 Posicionamento Académico e Institucional

- Usado em cursos de universidades: Madrid University, Link Campus University (Roma), Soochow University e Shenzhen University (China).
- Clientes institucionais incluem Charles Bridge Investment Group.

---

## 15. Reviews e Críticas Honestas (2024–2026)

### 15.1 Pontos Fortes Consensuais

| Ponto Forte | Detalhes |
|-------------|---------|
| Suite de robustez mais completa do mercado de retalho | WFA Matrix, SPP, Monte Carlo (9+ tipos), Cross Checks — combinação não igualada por concorrentes de retalho |
| Código exportado legível | Código MQL4/MQL5/EasyLanguage/C# não é obfuscado; o trader pode rever e modificar |
| Extensibilidade | Sistema de snippets Java permite customização quase ilimitada |
| Múltiplas plataformas | MT4, MT5, cTrader, TradeStation, MultiCharts numa só ferramenta |
| Cross-platform OS | Windows, Mac, Linux suportados |
| Roadmap público e equipa responsiva | Desenvolvimento activo; utilizadores participam nas prioridades |
| StockPicker único | Geração de estratégias de ranking multi-acções (declarado como único no mercado) |
| Modelo de negócio sem subscrição | Licença vitalícia; sem pagamento mensal obrigatório |
| Preço do hardware vs. alternativas | Não requer hardware dedicado para utilização básica; workstation consumer suficiente para começar |

### 15.2 Pontos Fracos e Críticas Comuns

| Crítica | Detalhes |
|---------|---------|
| Curva de aprendizagem íngreme | Semanas a meses para dominar; documentação considerada incompleta nalgumas áreas |
| Overfitting persistente apesar das ferramentas | Utilizadores reportam que estratégias "robustas" no SQX frequentemente falham em live; a batalha contra o overfitting é permanente |
| Discrepâncias de exportação | Backtests no SQX ≠ resultados na plataforma alvo; reportado como problema frequente, especialmente com estratégias de scalping |
| RAM intensivo | Workflows sérios requerem 32–64 GB RAM; hardware modesto é limitante |
| Interface datada | UI considerada complexa e não-intuitiva por newcomers |
| Preço elevado | $1.290–$4.900 é barreira de entrada significativa; Ultimate a $4.900 inclui actualizações vitalícias mas é caro |
| Sem garantia de rentabilidade | A geração automática produz muitas estratégias; a maioria falha em live; exige conhecimento para filtrar |
| False positives | A crítica mais profunda: mesmo com todos os filtros de robustez, a taxa de sucesso em live é baixa segundo utilizadores experientes |

### 15.3 Citações de Utilizadores Reais (de fóruns e reviews)

> "Estratégias que parecem perfeitas no software falham em live 95% das vezes — mesmo usando apenas 50% dos dados para aprendizagem, falham com dados reais 95% das vezes também."
> — Utilizador no NexusFi (nexusfi.com)

> "Tive problemas em reproduzir resultados com o código gerado pelo StrategyQuant que nunca tive com o Build Alpha."
> — Utilizador no Quora, comparando os dois produtos

### 15.4 Comparação com Concorrentes Directos

| Ferramenta | Força Principal | Fraqueza vs SQX | Preço Aproximado |
|------------|-----------------|-----------------|-----------------|
| **EA Studio** | Simplicidade, browser-based, rápido para começar | Menos testes de robustez; menos extensível | Subscrição mensal (~$50–$100/mês) |
| **Build Alpha** | Robustez técnica avançada, anti-overfitting superior, reprodutibilidade de código | Menos features de portfólio; menos markets suportados; curva de aprendizagem | ~$2.500–$4.000 (estimativa) |
| **Forex Strategy Builder Pro** | Mais barato, mais fácil, pesquisa exaustiva (não genética) | Menos robusto; menos mercados; sem StockPicker | ~$300–$500 |
| **Adaptrade Builder** | Mais tempo de mercado, TradeStation-focused | Menos diversidade de exporters; menos features de portfólio | ~$1.000–$3.000 |
| **MetaTrader Strategy Tester** | Gratuito com MT4/MT5; suporte de broker | Não gera estratégias; apenas testa; sem robustness avançado | Gratuito |

**Resumo do posicionamento:** O SQX é o mais completo e extensível mas também o mais caro e difícil. EA Studio é melhor para beginners. Build Alpha é preferido por traders quantitativos profissionais que valorizam reprodutibilidade e anti-overfitting. FSB Pro é para quem quer algo funcional e barato.

Referências: [Comparação EA Studio vs SQX (podcast)](https://podcasts.apple.com/us/podcast/strategy-quant-x-vs-ea-studio-which-is-the-best-forex/id1846288565?i=1000731951135) | [Comparação plataformas](https://jonathankinlay.com/2025/06/comprehensive-comparison-of-algorithmic-trading-platforms/) | [Build Alpha vs SQX (Quora)](https://www.quora.com/Who-has-tried-Build-Alpha-StrategyQuant-Adaptrade-Builder-and-gotten-an-opinion-on-which-one-is-better-Also-do-you-know-of-other-alternatives)

---

## 16. Casos de Uso Documentados

### 16.1 Workflows Públicos Validados

**No Nonsense Trader (nononsensetrader.com):**
- Publicou 4 workflows completos: GBPJPY D1, XAUUSD H1, NQ H1, GBPUSD H1.
- Workflows receberam validação explícita da equipa SQX de Praga.
- Abordagem baseada em múltiplos timeframes: TF curto para a ideia de estratégia; TF superior como filtro de tendência.

**Tomas Nesnidal:**
- Artigos documentados sobre estratégias automáticas que operam em dois timeframes.
- Referenciado frequentemente no fórum oficial como exemplo de abordagem metodológica.

**StatOasis:**
- Reviews detalhadas com screenshots e resultados de backtest reais.
- Guias de robustness testing com exemplos de configuração.
- [SQX Review StatOasis](https://statoasis.com/post/strategyquant-x-review-the-no-code-way-to-build-trading-strategies)

**QuantVPS:**
- Review técnica com configurações de hardware recomendadas e resultados de backtest.
- [QuantVPS Review](https://www.quantvps.com/blog/strategyquant-x-review)

### 16.2 Uso Institucional / Académico

- **Madrid University, Link Campus University (Roma), Soochow University, Shenzhen University:** Uso em cursos de trading algorítmico.
- **Charles Bridge Investment Group:** Declarado como cliente pela StrategyQuant Academy.

### 16.3 Presença em Fóruns Independentes

- **ForexFactory:** Múltiplos threads sobre SQX; debates sobre overfit; partilha de resultados de live.
- **Forex Peace Army:** Reviews de utilizadores; maioritariamente positivas com ressalvas sobre curva de aprendizagem.
- **NexusFi / BabyPips:** Discussões técnicas e comparações.
- **Reddit r/algotrading:** Menções frequentes; discussões sobre overfitting e workflow.

---

## 17. Linha Temporal de Versões

### 17.1 Major Releases Documentadas

| Build / Versão | Data Aproximada | Destaques Principais |
|----------------|-----------------|---------------------|
| SQ3 (3.x) | ~2010–2017 | Formato fixo de estratégia; exportação MQL4 only; base de utilizadores inicial |
| SQX Build ~100 (lançamento) | Verão/Outono 2018 | Reescrita completa; arquitectura de snippets Java; múltiplos exporters; sem formato fixo |
| Builds 100–129 | 2018–2021 | Adição progressiva de indicadores, features, estabilidade |
| Build 130 | ~2021 | Problemas de memória documentados (bug de alocação bloqueada em ~10 GB) |
| Build 131 | ~2021–2022 | Novos indicadores e snippets |
| Build 136 | Setembro 2023 | AlgoWizard redesenhado de raiz; suporte a múltiplos ficheiros simultâneos; Random Groups melhorados |
| Build 137 | Outubro 2023 | StockPicker engine "final" para live trading; bugfixes |
| Build 138 | ~Late 2023 | Portfolio Master integrado no SQX |
| Build 139 | ~2024 | Suporte a optimização de StockPicker; sem suporte a Windows 7/8/Server 2012 |
| Build 140 | ~2024 | Melhorias diversas (verificar changelog) |
| Build 141 | ~2024 | Portfolio Composer (novo módulo principal); Broker Profiles; filtros de trades sobrepostas no PortfolioMaster |
| Build 142 | ~Late 2024 / Early 2025 | Indicadores smoothing; Comparison Blocks; VWAP; pesos automáticos no Portfolio Composer |
| Build 143 | Janeiro 2026 | AlgoWizard reescrito de raiz (nova tecnologia); AI que gera estratégias por texto; ATR Risk-Based Sizing; robustness cross-checks para StockPicker |

### 17.2 Builds em Desenvolvimento (Roadmap)

Consultar [roadmap.strategyquant.com](https://roadmap.strategyquant.com) para funcionalidades em desenvolvimento, votação da comunidade, e estado de cada feature.

---

## Apêndice: Links de Referência Rápida

| Recurso | URL |
|---------|-----|
| Site oficial | https://strategyquant.com/ |
| Documentação | https://strategyquant.com/doc/ |
| What's New / Changelog | https://strategyquant.com/whatsnew/ |
| Blog oficial | https://strategyquant.com/blog/ |
| Fórum | https://strategyquant.com/forum/ |
| Codebase (snippets) | https://strategyquant.com/codebase/ |
| Roadmap público | https://roadmap.strategyquant.com |
| Academia (sq.academy) | https://sq.academy/ |
| QuantAnalyzer | https://strategyquant.com/quantanalyzer/ |
| QuantDataManager | https://strategyquant.com/quantdatamanager/ |
| AlgoCloud | https://algocloud.com/ |
| Telegram oficial | https://t.me/StrategyQuant |
| Pricing | https://strategyquant.com/pricing/ |
| FAQ | https://strategyquant.com/faq/ |
| Guia de programação | https://strategyquant.com/doc/programming-for-sq/introduction-2/ |
| Extending SQX (PDF) | https://strategyquant.com/wp-content/uploads/2018/12/Extending_SQX.pdf |
| No Nonsense Trader | https://nononsensetrader.com/category/strategy-quant-x/ |
| StatOasis Review | https://statoasis.com/post/strategyquant-x-review-the-no-code-way-to-build-trading-strategies |

---

*Documento compilado por Research Agent — Maio 2026. Informações marcadas com **(verificar)** requerem confirmação directa na documentação oficial ou no fórum antes de serem usadas como factos definitivos.*

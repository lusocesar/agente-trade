# StrategyQuant X — Playbook Profissional 2025/2026

> **Autor:** Research Agent | **Data:** Maio 2026  
> **Propósito:** Guia operacional para construção, validação e deployment de EAs com SQX — orientado a quem já vende packs de EAs para MT5 e quer um workflow profissional anti-overfit.

---

## Índice

1. [Estado Atual do SQX (2026)](#1-estado-atual-do-sqx-2026)
2. [Workflow Completo Recomendado](#2-workflow-completo-recomendado)
3. [Anti-Overfit — O Ponto Mais Crítico](#3-anti-overfit--o-ponto-mais-crítico)
4. [Configuração por Mercado](#4-configuração-por-mercado)
5. [Integração com Prop Firms](#5-integração-com-prop-firms)
6. [Hardware, Cloud e Infraestrutura](#6-hardware-cloud-e-infraestrutura)
7. [AI/ML e Novidades 2025/2026](#7-aiml-e-novidades-20252026)
8. [Recursos e Comunidade](#8-recursos-e-comunidade)
9. [Custos Reais (2026)](#9-custos-reais-2026)
10. [Resumo Executivo — 30/60/90 Dias](#10-resumo-executivo--306090-dias)

---

## 1. Estado Atual do SQX (2026)

### 1.1 Versão Atual

| Item | Detalhe |
|------|---------|
| **Versão mais recente** | Build 143.2708 |
| **Data de lançamento** | 15 de janeiro de 2026 |
| **Empresa** | StrategyQuant s.r.o. (Praga, República Checa) |
| **Fundador/CEO** | Maros Fric (Tomas Nesnidal é educador/escritor externo proeminente, não fundador) |
| **Exportação suportada** | MT4, MT5, cTrader, TradeStation, MultiCharts |

**Novidades do Build 143 (novembro 2025 → janeiro 2026):**
- AlgoWizard completamente reescrito do zero — mais estável, mais rápido, menos bugs
- **AI integrada no AlgoWizard**: descreve a estratégia em texto simples (inglês), o SQX gera-a automaticamente; também carrega uma estratégia existente e pede à AI para a melhorar
- Novo método de money management: **ATR Risk-Based Sizing** — ajusta o tamanho da posição dinamicamente com base na volatilidade do mercado
- Robustness cross-checks implementados para o motor AC (StockPicker / Single Asset)
- **Auto Retest melhorado**: suporta multi-símbolo e multi-timeframe para validar o edge da estratégia em múltiplos mercados
- New trading options no motor AC: "Allow Better Limit Fill" e "Limit Over" para backtests mais realistas

**Roadmap 2026 (verificar em [roadmap.strategyquant.com](https://roadmap.strategyquant.com/projects/sq4/roadmap)):**
- Integração de order flow em estratégias algo (anunciado pelo CEO, em desenvolvimento)
- Expansão do assistente AI para configuração de projetos completos
- Melhorias de estabilidade e compatibilidade cross-platform

---

### 1.2 Edições e Preços

> **Nota importante:** Os preços variam ligeiramente consoante região, promoções e método de pagamento. Confirma sempre em [strategyquant.com/pricing](https://strategyquant.com/pricing/).

| Edição | Preço (one-time) | O que inclui |
|--------|-----------------|--------------|
| **Starter** | ~$1.290 | Software base, building blocks standard, suporte e updates 1 ano |
| **Professional** | ~$1.490–$2.490* | Tudo do Starter + building blocks avançados, robustness testing completo, otimizador | 
| **Ultimate** | ~$2.900–$4.900* | Tudo do Pro + suporte e updates lifetime, vídeos educativos, subscrição de dados lifetime |

*Os valores variam consoante a fonte. O site oficial é a referência. Parcelamento em 12x disponível (acréscimo ~10%).*

**Renovação após o 1.º ano (Starter/Pro):**
- Updates e suporte adicionais: ~$300/ano
- Sem renovação: o software continua a funcionar, mas não recebe novas builds

**QuantDataManager (ferramenta de dados):**
- Incluído com qualquer licença full de SQX
- Versão Pro (downloads verificados, CDN 10–15x mais rápido, sem gaps): subscrição separada ou incluída no Ultimate

---

### 1.3 Add-ons e Produtos Complementares

| Produto | O que é | Vale a pena? |
|---------|---------|-------------|
| **AlgoWizard** | Construtor visual no-code de estratégias (integrado no SQX desde Build 143) | Já incluído — usar sempre para arranque rápido |
| **QuantAnalyzer** | Analisador de performance de EAs (import de MT4/MT5, relatórios detalhados) | Sim — grátis em versão base, Pro pago |
| **QuantDataManager** | Gestor de dados históricos (Dukascopy, Darwinex, crypto) | Sim — incluído no SQX |
| **StrategyQuant Academy** | Cursos oficiais (ver Secção 8) | Sim para iniciantes |
| **Quantfier** | Produto separado da SQ (verificar em strategyquant.com — pode ter sido descontinuado ou integrado) | Verificar estado atual |

---

### 1.4 Concorrentes Diretos — Quando Usar Quê

| Ferramenta | Pontos Fortes | Quando Escolher |
|-----------|--------------|----------------|
| **StrategyQuant X** | Feature set mais completo, exportação multi-plataforma, AI integrada, portfolio building, institutional-grade | Quem precisa de workflow completo, multi-mercado, prop firm + venda de EAs |
| **EA Studio** | Velocidade, simplicidade, curva de aprendizagem curta, SaaS (sem instalação) | Forex simples, geração rápida, utilizadores menos técnicos |
| **Build Alpha** | Robustness testing superior (White's Reality Check, SPA tests), geração de código mais fiável | Traders quant/técnicos que priorizam rigor estatístico máximo |
| **Forex Strategy Builder Pro** | Open source, gratuito, simples | Orçamento zero, estratégias simples |
| **Adaptrade Builder** | Bom para futuros US | Futures traders americanos |

**Recomendação para o teu caso (vendedor de EAs MT5):** SQX é a escolha correta. O ecosystem completo (SQX + QuantAnalyzer + QuantDataManager) cobre todo o ciclo, a exportação para MT5 é madura, e o portfolio building é essencial para packs de EAs.

---

## 2. Workflow Completo Recomendado

### Visão Geral do Processo

```
DADOS → BUILD → PRÉ-FILTRO → ROBUSTNESS → WALK-FORWARD → PORTFOLIO → DEMO → LIVE
```

Este workflow assume que separas a máquina de **geração** (CPU pesado) da máquina de **execução** (VPS de trading).

---

### 2.1 Fase 0 — Preparação de Dados

**Regra de ouro:** Dados de má qualidade = estratégias inválidas. Não há robustness tests que compensem dados com gaps.

#### Fontes Recomendadas por Mercado

| Mercado | Fonte Gratuita | Fonte Paga | Qualidade |
|---------|---------------|-----------|-----------|
| Forex majors | Dukascopy (via QuantDataManager) | Darwinex | Tick — anos disponíveis |
| XAUUSD | Dukascopy | — | Tick disponível |
| Índices (SPX, NAS, US30) | Dukascopy (limitado) | Quandl, brokerage feed | M1 mínimo |
| Crypto | QuantDataManager (crypto source) | — | M1 |

**Configuração no QuantDataManager:**
1. Abre o QuantDataManager (incluído no SQX)
2. Add Symbol → seleciona Dukascopy como fonte
3. Escolhe entre **TICK** (recomendado) ou **1M** 
4. Atenção ao timezone: os dados Dukascopy estão em **UTC** — clona/converte para o timezone do teu broker (normalmente GMT+2/+3)
5. Ajusta o **DST (Daylight Saving Time)** manualmente se o teu broker segue regras diferentes da UE

**Período mínimo recomendado:**
- Forex majors: mínimo 15 anos (2010–2025) — idealmente desde 2003
- XAUUSD: mínimo 10 anos
- Índices: mínimo 8 anos (dados mais antigos têm regimes diferentes)

**Tick Data Suite (TDS) vs QuantDataManager:**
- O TDS (produto de terceiros, ~$97–$197) é usado especificamente para fazer backtests em MT4/MT5 com dados de tick a 99% de modelação. Se usas o SQX como ferramenta de geração + MT5 para backtest de verificação, o TDS ainda tem utilidade. Para geração dentro do próprio SQX, o QuantDataManager é suficiente.

---

### 2.2 Fase 1 — Configuração do Builder (Geração)

#### Configurações Base do Projeto

```
Motor recomendado: Genetic Evolver (para forex/indices/commodities)
Timeframe principal: H1 (forex majors), H1 (gold), M15/H1 (índices)
Período de geração: 60-70% dos dados totais (IS inicial)
```

#### Building Blocks — O Que Ativar e Desativar

**Ativar (boa relação sinal/ruído):**
- RSI, Moving Averages (SMA, EMA), ADX, ATR, Bollinger Bands
- Candlestick patterns básicos (Engulfing, Doji)
- Time filters (sessão Londres, NY)
- Entry: Market, Limit, Stop
- Exit: Fixed SL/TP, Trailing Stop, Time-based exit
- Filtro SMA200 ("Close > SMA200") para tendência

**Desativar ou usar com cautela (risco de overfit ou banidos em prop firms):**
- Grid / Martingale (banidos em prop firms; aumentam exponencialmente o DD)
- Estratégias de hedging (banidas em muitas prop firms)
- HFT / scalping em M1 com muitos indicadores (overfit quase garantido)
- Demasiados indicadores por condição (>3–4 indicadores por entrada = red flag)
- Building blocks muito específicos sem edge comprovado

**Presets recomendados por asset class:**
- Forex: começar com presets de tendência + filtro de volatilidade (ATR)
- Gold: presets de momentum/breakout (range amplo, gaps frequentes)
- Índices: presets de tendência intraday, evitar overnight sem SL alargado

#### Parâmetros de Geração Típicos

| Parâmetro | Valor Recomendado | Notas |
|-----------|------------------|-------|
| Geração por sessão | 2.000–10.000 estratégias | Mais não é melhor — qualidade do filtro é o que conta |
| Máx. condições por entrada | 2–3 | Acima de 3 = overfit territory |
| Máx. parâmetros otimizados | 5–8 | Menos parâmetros = mais generalização |
| Período In-Sample (build) | 70% dos dados | Ex: 2003–2018 de 2003–2023 |
| Minimum trades | 100 (H1), 200 (M30) | Abaixo disso não há significância estatística |

---

### 2.3 Fase 2 — Filtros de Pré-Validação (Antes dos Robustness Tests)

Aplica estes filtros **durante** a geração para não acumular lixo:

| Filtro | Valor Mínimo/Máximo | Motivo |
|--------|-------------------|--------|
| Profit Factor (IS) | ≥ 1.3 | Abaixo disso raramente sobrevive ao OOS |
| Net Profit (IS) | > 0 (óbvio) | Elimina estratégias negativas |
| Max Drawdown | < 25–30% do Net Profit | Rácio risco/retorno aceitável |
| Número de Trades | ≥ 100 (por período de build) | Significância estatística mínima |
| Stagnation | < 30% do período total sem novos máximos | Evita estratégias com longos períodos flat |
| Average Trade Duration | > 1 barra | Filtra pseudo-HFT e lookahead |
| Consecutive Losses | < 10 | Gestão de risco psicológico |

**Filtro OOS automático durante build:**
- Define 20–30% dos dados como **OOS bloqueado** desde o início
- O SQX usa apenas os dados IS para gerar/otimizar — o OOS é preservado para validação posterior
- Nunca uses os dados OOS para ajustar filtros (data snooping bias)

---

### 2.4 Fase 3 — Robustness Tests (Ordem Recomendada)

Corre os testes nesta sequência — o mais rápido primeiro para eliminar cedo:

#### Passo 1: Monte Carlo (5–15 minutos por estratégia)

**Objetivo:** verificar se a estratégia sobrevive a condições adversas aleatórias.

Configurações recomendadas:
- **200 simulações** mínimo (500 para análise mais rigorosa)
- Randomize: spread, slippage, ordem dos trades, parâmetros de entrada
- Threshold de aprovação: Profit Factor médio ≥ 1.1 após Monte Carlo; percentil 5% do Net Profit ainda positivo

#### Passo 2: Parameter Sensitivity (Walk-Forward Matrix)

**Objetivo:** confirmar que a estratégia não depende de valores de parâmetros muito específicos.

- Cria uma grelha de variações dos parâmetros principais (±10%, ±20%, ±50%)
- Se a performance colapsa com pequenas alterações → overfit confirmado → elimina
- Se a performance mantém-se razoavelmente estável → sinal positivo de robustez

#### Passo 3: Retest em Dados Diferentes

**Objetivo:** validar que o edge não é específico de um único dataset.

Sequência de retests (Profit Factor ≥ 1 em cada):
1. **OOS principal**: período reservado desde o início (ex: 2022–2025)
2. **OOS passado**: dados antigos não usados no build (ex: 2003–2009)
3. **Timeframe inferior**: se builded em H1, testar em M30
4. **Timeframe superior**: se builded em H1, testar em H4
5. **Par diferente correlacionado**: EURUSD → testar em GBPUSD ou USDJPY
6. **Stress de slippage**: adicionar 3–5 pips de slippage extra

#### Passo 4: Walk-Forward Analysis (o mais importante)

Ver secção 2.5.

#### Passo 5: What-If Analysis

- Simula cenários extremos: crash de mercado, período de alta volatilidade, mudanças de regime
- Se a estratégia colapsa completamente em 2020 (COVID crash) ou 2022 (inflação), avalia se é aceitável

---

### 2.5 Walk-Forward Analysis — Configuração Detalhada

O Walk-Forward é o teste de robustez mais importante do SQX. **Uma estratégia que passa WFA tem alta probabilidade de edge real.**

#### Parâmetros Recomendados

| Parâmetro | Valor Típico | Notas |
|-----------|-------------|-------|
| **Out-of-Sample %** | 25–33% | Ex: 33% = 70% IS + 30% OOS por janela |
| **Walk-Forward Runs** | 6–10 passes | Mais passes = mais robusto mas mais lento |
| **Tipo** | Rolling (anchored para mercados trending) | Rolling é o standard para forex |
| **Período total** | Mínimo 5 anos | Abaixo disso, insuficiente |

#### Exemplo Concreto (EURUSD H1, dados 2010–2025)

```
Dados totais: 15 anos (2010–2025)
OOS % = 30%
Runs = 7

Janela 1: Build 2010–2012, Test 2012–2012.9
Janela 2: Build 2010–2013, Test 2013–2013.9
...
Janela 7: Build 2010–2018, Test 2018–2019

OOS Final bloqueado: 2019–2025 (para validação independente)
```

#### Como Interpretar os Resultados

- **WF Efficiency ≥ 50%**: sinal positivo (a estratégia OOS performa ≥ 50% do IS)
- **WF Efficiency < 30%**: red flag — possível overfit
- **Profit Factor OOS consistente ≥ 1.0 em todos os passes**: requisito mínimo
- Procura consistência, não resultados espetaculares num pass e negativos noutros

---

### 2.6 Fase 4 — Portfolio Building

**Objetivo:** combinar estratégias não correlacionadas para reduzir o DD agregado e suavizar a equity curve.

**Processo no Portfolio Master do SQX:**
1. Coloca as estratégias aprovadas no Portfolio Master
2. Filtra por **correlação < 0.3** entre pares de estratégias
3. Otimiza a alocação de capital por estratégia (equal weight como ponto de partida)
4. Testa o portfolio em conjunto no período OOS
5. Verifica que o Max DD do portfolio é inferior ao das estratégias individuais (se não for, há correlação oculta)

**Regras práticas:**
- Não combinar mais de 3–5 estratégias no mesmo ativo/timeframe sem validação rigorosa
- Misturar mercados (forex + gold + índices) é a melhor forma de descorrelacionar
- Equity curves que disparam todas ao mesmo tempo = correlação elevada = falsa diversificação

---

### 2.7 Fase 5 — Demo e Live Deployment

**Antes de ir a live, obrigatório:**
1. Corre a estratégia em **demo por 4–8 semanas** no broker real (não no broker de geração)
2. Compara os resultados com o backtest: slippage, fills, horários de sessão
3. Verifica que o EA gerado pelo SQX compila sem erros no MetaEditor do MT5
4. Testa com um micro-lote em conta live antes de escalar

**Setfile e configuração de deployment:**
- O SQX exporta o EA para MT5 com todos os parâmetros configuráveis no setfile
- Define um **Magic Number único** por EA (evitar conflitos se correres múltiplos EAs no mesmo broker)
- Configura o broker profile (spread médio, comissão, slippage típico) para que o SQX gere código com estas realidades incorporadas
- Ativa **Stop Loss obrigatório** em todas as estratégias — sem SL não passas em prop firms nem sobrevives em live

**Separação de máquinas (crítico):**
- Máquina de geração (SQX): desktop/server potente (ver Secção 6)
- Máquina de execução (MT5 live): VPS dedicado de baixa latência, próximo do servidor do broker

---

## 3. Anti-Overfit — O Ponto Mais Crítico

### 3.1 O Que é Overfitting no Contexto SQX

Overfitting é quando a estratégia aprendeu o ruído dos dados históricos em vez de um edge real. O genetic programming do SQX, ao evoluir milhares de estratégias, tem uma tendência natural para over-fit — especialmente se os filtros forem fracos.

**Números realistas da comunidade:**
- De cada 10.000 estratégias geradas, tipicamente **1–5 sobrevivem** a um processo rigoroso e vão a live
- Estratégias que parecem "perfeitas" no backtest falham em live ~95% das vezes (dados de utilizadores experientes)
- Uma estratégia robusta em live raramente dura mais do que 1–3 anos sem re-optimização

---

### 3.2 Sinais Claros de Overfit

| Sinal | Descrição |
|-------|-----------|
| **IS muito superior ao OOS** | WF Efficiency < 30%; PF IS = 2.5 mas PF OOS = 0.9 |
| **Equity curve perfeita no IS** | Sem drawdowns significativos, crescimento linear — irrealista |
| **Muitos parâmetros otimizados** | >8–10 parâmetros = perigoso |
| **Sensibilidade extrema a parâmetros** | Mudar um parâmetro em ±10% colapsa a estratégia |
| **Poucos trades no IS** | <50–80 trades = não há significância, qualquer resultado é ruído |
| **Performance depende de um único período** | Remove 2020 dos dados e a estratégia desaparece |
| **Falha imediata em dados de outros brokers** | Sinais de lookahead ou cherry-picking de spread |
| **Trades no primeiro e último dia dos dados** | Possível lookahead bias — verificar |

---

### 3.3 Técnicas Modernas para Reduzir Overfitting

**1. Limitar a complexidade desde o início (mais eficaz):**
- Máximo 2–3 condições de entrada
- Máximo 5–7 parâmetros otimizáveis
- Usar indicadores simples e bem conhecidos (não experimentar indicadores obscuros)
- Evitar combinar mais de 2 timeframes por estratégia

**2. Bloquear OOS desde o início:**
- Reserva 30% dos dados como OOS bloqueado antes de começar a gerar
- Nunca touches nesses dados até ter a estratégia final validada
- Usa este OOS **uma única vez** para a decisão go/no-go

**3. Multi-símbolo e multi-timeframe stress:**
- Uma estratégia EURUSD H1 deve ter PF ≥ 1.0 em GBPUSD H1, EURUSD H4, e EURUSD M30
- Se funcionar só num par e num timeframe específico = suspeito

**4. Robustness Cross-Check automatizado:**
- No SQX, ativa o Robustness Cross-Check durante o build
- Define critérios de aprovação em todos os retests antes de aceitar uma estratégia

**5. Edge Ratio:**
- O SQX calcula o Edge Ratio — procura valores > 1.0 (o edge do sistema é superior ao ruído aleatório)
- Ver [strategyquant.com/blog/edge-ratio-in-strategyquant-x/](https://strategyquant.com/blog/edge-ratio-in-strategyquant-x/) para detalhes

---

### 3.4 Checklist — O Que Não Fazer (Erros Comuns)

- [ ] **Usar o período OOS para ajustar filtros** (transforma o OOS em IS — invalida tudo)
- [ ] **Gerar durante poucos dias e esperar resultados excelentes** (processo demora semanas)
- [ ] **Confiar num backtest MT5 sem verificar o broker profile** (spread/comissão incorretos = resultados fantasiosos)
- [ ] **Otimizar parâmetros até a estratégia parecer boa** (isso é a definição de curve-fitting)
- [ ] **Não correr walk-forward** ("muito lento" não é desculpa)
- [ ] **Testar só no período que "corre bem"** (cherry-picking de dados)
- [ ] **Usar múltiplos indicadores complexos por entrada** (>3 indicadores = overfit quase garantido)
- [ ] **Ir a live imediatamente sem demo** (a execução real é sempre diferente do backtest)
- [ ] **Não usar SL em todas as estratégias** (banido em prop firms e suicídio em live)
- [ ] **Misturar estratégias correlacionadas no portfolio** (ilusão de diversificação)

---

## 4. Configuração por Mercado

### 4.1 Forex Majors (EURUSD, GBPUSD, USDCAD)

| Parâmetro | Configuração Recomendada |
|-----------|------------------------|
| **Timeframe principal** | H1 (melhor equilíbrio sinal/ruído para forex) |
| **Período de dados** | 2003–presente (Dukascopy, tick ou M1) |
| **Tipo de estratégia** | Tendência + Mean reversion (mistura equilibrada) |
| **Building blocks** | RSI, SMA/EMA, ATR, ADX; filtro SMA200 |
| **Número mínimo de trades** | 150 (H1); 300 (M30) |
| **Profit Factor mínimo IS** | 1.3 |
| **Max Drawdown aceitável** | < 20% |
| **Money Management** | Fixed fractional (1–2% por trade); ou ATR-based sizing |
| **Sessões ativas** | Londres + NY overlap (13h00–17h00 UTC) |
| **Exit logic** | SL/TP fixo baseado em ATR; evitar trailing stop muito curto |

**Exemplo de workflow (EURUSD H1):**
- Training: 2009–2015
- IS validation: 2015–2018
- OOS bloqueado: 2018–2025
- Retest pass: GBPUSD H1, EURUSD H4, EURUSD M30, slippage +5 pips, Monte Carlo 200 sims
- WFA: 30% OOS, 7 passes, rolling

---

### 4.2 XAUUSD (Gold)

| Parâmetro | Configuração Recomendada |
|-----------|------------------------|
| **Timeframe principal** | H1 (o gold em M15/M30 é muito ruidoso) |
| **Período de dados** | 2010–presente (o gold pré-2010 tem regime diferente) |
| **Tipo de estratégia** | Momentum/breakout; mean reversion funciona mas com SL mais largo |
| **Building blocks** | ATR (obrigatório), Bollinger Bands, RSI, Price Action (Engulfing) |
| **Número mínimo de trades** | 100 |
| **Profit Factor mínimo IS** | 1.4 (o gold tem spreads mais altos, exige PF maior) |
| **Max Drawdown aceitável** | < 25% (o gold tem drawdowns naturalmente mais elevados) |
| **Money Management** | ATR Risk-Based Sizing (nova feature do Build 143 — ideal para gold) |
| **Atenção especial** | Spreads variáveis (até 50–80 pips em momentos de stress); usa spread médio realista no backtest |
| **Filtro de sessão** | Evitar abertura europeia e US (spreads alargam); prefere overlap Londres/NY |

**Notas específicas do gold:**
- O XAUUSD tem gaps frequentes (weekends, news). Configura o builder para tolerar gaps.
- Estratégias que funcionam no EURUSD raramente funcionam no gold sem ajustes — as características de volatilidade são diferentes.
- Retest em XAGUSD (prata) como stress test de correlação.

---

### 4.3 Índices (SPX500, NAS100, US30)

| Parâmetro | Configuração Recomendado |
|-----------|------------------------|
| **Timeframe principal** | M15–H1 (índices têm mais ruído intraday, H1 é mais estável) |
| **Período de dados** | 2010–presente mínimo; idealmente 2005–presente |
| **Tipo de estratégia** | Tendência intraday; evitar overnight sem SL largo (gap risk) |
| **Building blocks** | RSI, MACD, ATR, Volume (quando disponível), sessão americana |
| **Número mínimo de trades** | 100 |
| **Profit Factor mínimo IS** | 1.3 |
| **Max Drawdown aceitável** | < 20% |
| **Money Management** | Fixed fractional 1%; nunca sem SL (gaps noturnos são devastadores) |
| **Sessões** | Sesão NY (14h30–21h00 UTC) — evitar horas de pré-market |
| **Spreads no backtest** | SPX: ~0.5–1 ponto; NAS: ~1–2 pontos; US30: ~2–3 pontos (confirma com broker) |

**Cuidados específicos dos índices:**
- Correlação elevada entre SPX, NAS, US30 — não combinar no portfolio sem validação
- 2020 COVID crash e 2022 rate hike são períodos de stress obrigatórios no IS
- Dados de qualidade para índices CFD podem ser mais difíceis de obter que forex

---

## 5. Integração com Prop Firms

### 5.1 Regras das Principais Prop Firms (2026)

| Firma | Daily DD | Overall DD | Profit Target | Regras especiais |
|-------|---------|-----------|--------------|-----------------|
| **FTMO** (2-step) | 5% do saldo inicial | 10% estático | 10% | Sem martingale, sem grid |
| **FTMO** (1-step) | 3% do saldo inicial | 10% estático | 10% | Idem |
| **The5ers** | 4% | 10% | 8% | Sem hedging, sem HFT |
| **E8 Funding** | 5% | 8% | 8% | Sem martingale |
| **FundedNext** | 5% | 10% | 10% | Sem grid, sem martingale |

**Como o FTMO calcula o Daily DD:**
- Mede desde a meia-noite de Praga (CET)
- Inclui P&L fechado + P&L flutuante
- Ex: -$3.200 fechado + -$1.900 floating = -$5.100 → breach num conta de $100k se o limite for $5.000

---

### 5.2 Configurações SQX para Prop Firms

#### Building Blocks a Excluir Completamente

- **Martingale** (não é suportado nativamente no SQX, mas pode ser criado no AlgoWizard — NÃO criar)
- **Grid / Anti-martingale** (banido na maioria das prop firms)
- **Hedging** (abrir longs e shorts simultâneos no mesmo par — banido)
- **Scalping ultra-rápido** (trades < 1 minuto — classificado como HFT em muitas firmas)
- **Estratégias de arbitragem** (banidas universalmente)

#### Configurações Obrigatórias para Prop Firm Compliance

**No próprio EA gerado (configurar antes de exportar):**

```
[Risk Management]
- Stop Loss: OBRIGATÓRIO em todas as ordens (hard SL)
- Max Daily Loss: implementar via variável de drawdown diário (verificar código gerado)
- Max Overall Loss: implementar via variável de equity máxima alcançada

[Filtros]
- News Filter: ativar (evitar trades 30 min antes/depois de high-impact news)
  → Usar serviço de news externo (Forex Factory calendar via MQL5 library)
- Session Filter: limitar trading a horas específicas (evitar abertura asiática com spread alto)
```

**Parâmetros de risco no setfile (exemplo para conta $100k FTMO):**
```
RiskPercent = 0.5  // 0.5% por trade (conservador para challenge)
MaxDailyLossPercent = 4.0  // Abaixo do limite de 5% (margem de segurança)
MaxOverallLossPercent = 8.0  // Abaixo do limite de 10%
NewsFilterMinutes = 30  // Pausa 30 min antes e depois de news
MagicNumber = 12345  // Único por EA
```

---

### 5.3 "Funding Mode" — Boas Práticas

Não existe uma funcionalidade nativa chamada "Funding Mode" no SQX (verificar se foi adicionada em builds recentes). O que a comunidade faz é:

1. **Criar dois setfiles por estratégia:**
   - `EA_NomeDaEstrategia_Challenge.set` — risk reduzido, conservador
   - `EA_NomeDaEstrategia_Live.set` — risk normal após ficar funded

2. **Backtesting com broker profile da prop firm:**
   - Configura o spread e comissão exatos da conta FTMO/The5ers no broker profile do SQX
   - Muitas prop firms usam IC Markets ou similar como liquidity provider

3. **Validação adicional para prop firms:**
   - Corre o OOS no período da tua simulação de challenge (ex: últimos 6 meses)
   - Verifica que nenhum período de 30 dias teria atingido o daily DD limit

4. **Não usar overnight sem proteção:**
   - Muitas prop firms têm regras sobre posições overnight — configura o EA para fechar antes do rollover se necessário

---

## 6. Hardware, Cloud e Infraestrutura

### 6.1 SQX é CPU-Bound — Consequências Práticas

O SQX utiliza **todos os núcleos disponíveis** para processamento paralelo. GPU não é relevante. Mais núcleos = mais estratégias testadas por hora.

**Benchmarks orientativos:**
- i5 4-core (2018): ~100 estratégias/hora em EURUSD H1
- i7 8-core (2021): ~300–500 estratégias/hora
- Ryzen 9 16-core: ~800–1.200 estratégias/hora
- Xeon 32-core (servidor): ~2.000+ estratégias/hora

---

### 6.2 Configurações de Hardware

| Cenário | CPU | RAM | Armazenamento | Custo aprox. |
|---------|-----|-----|--------------|-------------|
| **Mínimo funcional** | 4 núcleos (i3/Ryzen 3) | 8 GB | 250 GB SSD | Hardware existente |
| **Recomendado** | 8–12 núcleos (i7/Ryzen 7) | 32 GB | 500 GB NVMe SSD | €800–1.500 |
| **Profissional** | 16+ núcleos (Ryzen 9/i9) | 64 GB | 1 TB NVMe | €2.000–3.500 |
| **Servidor dedicado** | 32+ núcleos (Xeon/EPYC) | 64–128 GB | 1 TB NVMe | €50–150/mês (Hetzner) |

**Nota sobre RAM:**
- 8 GB: limitação severa — consegues poucos milhares de estratégias em memória
- 32 GB: confortável para a maioria dos projetos
- 64 GB: ideal; acima disso o retorno marginal é baixo — investe melhor em mais CPU

---

### 6.3 VPS/Cloud vs Máquina Local vs Servidor Dedicado

| Opção | Prós | Contras | Recomendação |
|-------|------|---------|-------------|
| **Desktop local** | Custo zero adicional, controlo total | Liga/desliga com o PC, sem redundância | OK para começar |
| **VPS partilhado** | Barato, sempre ligado | Recursos partilhados — CPU throttled sob carga pesada, **não recomendado para geração** | Usar só para execução MT5 |
| **Servidor dedicado (Hetzner)** | CPU dedicado, bom preço, sempre ligado | Custo mensal, gestão técnica | **Melhor para geração 24/7** |
| **Cloud (AWS/Azure)** | Escalável | Caro para uso contínuo, egress costs | Não compensatório para SQX |

**Setup recomendado (profissional, custo-benefício):**
- **Máquina local** (Ryzen 9 / 32 GB RAM): geração de estratégias em sessões intensivas (overnight, weekends)
- **Hetzner Dedicated Server** (i7/Ryzen 7, 64 GB RAM, ~€70/mês): builds longos que ficam a correr dias seguidos sem interrupção
- **VPS de trading** (baixa latência, próximo do broker): execução dos EAs em MT5 live

**Hetzner como opção de build:**
- Servidores dedicados disponíveis a partir de €39/mês (AX41 com Ryzen 5 e 64 GB RAM)
- Referência da comunidade SQX: "um servidor i7 / 64 GB RAM por €50/mês bate qualquer VPS partilhado"

---

### 6.4 Fluxo Completo: Export → Setfile → Broker → VPS

```
[SQX Desktop/Server]
    │
    ▼ Exportar EA para MT5 (ficheiro .ex5)
[Ficheiro .ex5 + Setfile .set]
    │
    ▼ Upload para VPS de trading via SFTP/RDP
[VPS MT5 Live]
    ├── Abrir MT5
    ├── Copiar .ex5 para /MQL5/Experts/
    ├── Copiar .set para /MQL5/Presets/
    ├── Attach EA ao gráfico correto (par + timeframe)
    ├── Carregar setfile com parâmetros
    ├── Verificar Magic Number (único)
    ├── Verificar AutoTrading ativado
    └── Monitorizar primeiras 48h
```

**VPS para execução (recomendações):**
- Latência < 10ms para o servidor do broker
- Windows Server (MT5 corre nativamente)
- Mínimo 2 GB RAM (4 GB se correres 5+ EAs)
- QuantVPS, ForexVPS, BeeksFX, Vultr (NY/London datacenters)

---

## 7. AI/ML e Novidades 2025/2026

### 7.1 AI no SQX — O Que Há Agora (Build 143)

O SQX integrou AI de forma significativa no Build 143 (Q4 2025):

**SQ AI Wizard (dentro do AlgoWizard):**
- Escreves uma descrição em linguagem natural (inglês): ex. "Create a mean reversion strategy for EURUSD H1 using RSI and Bollinger Bands with fixed risk of 1% per trade"
- A AI gera uma estratégia completa pronta a backtesting
- Alternativa: carregas uma estratégia existente e pedes à AI para a melhorar ou adaptar
- Não substitui o processo de validação — é um ponto de partida, não um oráculo

**Limitações declaradas:**
- A qualidade da estratégia gerada pela AI ainda depende da qualidade do prompt
- Não elimina a necessidade de robustness testing — uma boa estratégia AI-generated ainda falha sem WFA e Monte Carlo
- O modelo AI usado não foi publicamente divulgado (provavelmente integração com API externa — verificar)

**CEO Plans 2025 (anunciado):**
- AI para configurar projetos completos (não apenas estratégias individuais)
- Integração de **order flow** em estratégias algo
- AI para explicar features e guiar utilizadores iniciantes

---

### 7.2 Ferramentas Externas Complementares

| Ferramenta | Como Complementa o SQX | Curva de Aprendizagem |
|-----------|------------------------|----------------------|
| **Python + vectorbt** | Validação independente de estratégias exportadas do SQX; backtesting ultra-rápido; análise de correlação de portfolio | Média (requer Python) |
| **QuantConnect** | Backtesting em cloud com dados profissionais; útil para índices onde os dados do SQX são limitados | Alta |
| **ChatGPT/Claude** | Analisar código MQL5 gerado pelo SQX, identificar bugs, sugerir melhorias na lógica | Baixa |
| **QuantAnalyzer** | Análise detalhada de resultados de EAs em live (importa histórico MT5 com magic number) | Baixa |
| **Forex Factory Calendar (API)** | News filter no EA exportado — verificar que as datas de news estão corretas | Baixa |

**Workflow Python + SQX (avançado):**
1. SQX gera e filtra estratégias → exporta lista de sinais/trades
2. Python/vectorbt re-valida a estratégia com dados de fonte diferente (Yahoo Finance, Alpha Vantage)
3. Se a estratégia sobrevive a esta validação independente → candidata forte a live

---

### 7.3 Tendências da Comunidade SQX em 2025/2026

- Foco crescente em **prop firm compatibility** — muitos utilizadores focam-se exclusivamente em challenges
- Adoção do **ATR Risk-Based Sizing** como standard para gestão de risco (substituindo fixed lots)
- Interesse em **portfolio de EAs** em vez de estratégia única — reduz correlação e DD
- Debate sobre AI-generated strategies vs genetic programming clássico — ainda sem consenso
- Crescente integração de ferramentas externas (Python, Claude) para validação independente

---

## 8. Recursos e Comunidade

### 8.1 Documentação Oficial

| Recurso | URL | O que encontras |
|---------|-----|----------------|
| **Documentação SQX** | [strategyquant.com/doc](https://strategyquant.com/doc) | Manual completo, walk-forward, building blocks, robustness |
| **QuantDataManager Docs** | [strategyquant.com/doc/quantdatamanager/](https://strategyquant.com/doc/quantdatamanager/) | Setup de dados, Dukascopy, export para MT5 |
| **Blog oficial** | [strategyquant.com/blog](https://strategyquant.com/blog) | Tutoriais práticos, novidades, exemplos |
| **What's New** | [strategyquant.com/whatsnew/](https://strategyquant.com/whatsnew/) | Changelog de todas as builds |
| **Roadmap** | [roadmap.strategyquant.com](https://roadmap.strategyquant.com/projects/sq4/roadmap) | Funcionalidades planeadas |
| **User's Guide PDF** | [StrategyQuantX_Help.pdf](https://1859438673.rsc.cdn77.org/ninstall/sq4/StrategyQuantX_Help.pdf) | Manual completo para download |

---

### 8.2 Cursos e Formação

| Curso | Instrutor | Preço atual | Duração/Conteúdo |
|-------|-----------|------------|-----------------|
| **Creating Strategies Using Templates** | Kornel Mazur | $250 (orig. $390) | Templates práticos, workflow |
| **Algo Wizard Essentials** | Kornel Mazur | $99 (orig. $199) | AlgoWizard passo a passo |
| **VPS and Live Trading** | Tomas Vanek | $99 (orig. $149) | Deployment, VPS, live management |
| **Strategy Provider** | Tomas Vanek | $290 (orig. $390) | Vender estratégias, provider model |
| **StrategyQuant MasterClass** | Zdenek Sydney Zanka | $390 (orig. $790) | Bundle 24h — o mais completo |
| **StrategyLab** | — | Grátis | Introdução, adequado para começar |

Plataforma: [sq.academy](https://sq.academy/)

**Cursos de terceiros:**
- **Tomas Nesnidal** — trader checo, formador independente, muito ativo na comunidade SQX; procura no YouTube e no fórum oficial
- **Petko Aleksandrov** (EA Forex Academy) — tem conteúdo comparativo SQX vs EA Studio

---

### 8.3 Fórum, Discord e Comunidade

| Canal | URL/Acesso | O que encontras |
|-------|-----------|----------------|
| **Fórum Oficial SQX** | [strategyquant.com/forum/](https://strategyquant.com/forum/) | Discussões técnicas, building blocks, workflows, bugs |
| **Discord Técnico (oficial)** | Acesso via fórum/website SQX | Suporte técnico de programação |
| **Discord StatOasis** | Via YouTube de StatOasis | Comunidade independente, discussões práticas |
| **Reddit r/algotrading** | [reddit.com/r/algotrading](https://reddit.com/r/algotrading) | Discussões gerais, comparações de ferramentas |
| **Forex Factory** | [forexfactory.com](https://forexfactory.com) | Threads sobre SQX, partilha de resultados |

---

### 8.4 YouTube

| Canal | Conteúdo | Nível |
|-------|---------|-------|
| **StrategyQuant oficial** | Tutoriais de features, novidades de builds | Iniciante–Intermédio |
| **StatOasis** | Reviews independentes, testes práticos | Intermédio |
| **Tomas Nesnidal** (procurar no YouTube) | Workflows avançados, filosofia de trading sistemático | Avançado |
| **Petko Aleksandrov / EA Forex Academy** | Comparações, tutoriais SQX | Iniciante–Intermédio |

---

### 8.5 Leitura Complementar

**Livros:**
- *Building Reliable Trading Systems* — Keith Fitschen (robustez, walk-forward)
- *Algorithmic Trading* — Ernie Chan (fundamentos quantitativos)
- *Evidence-Based Technical Analysis* — David Aronson (rigor estatístico em TA)
- *Advances in Financial Machine Learning* — Marcos López de Prado (ML aplicado a trading)

**Papers relevantes:**
- *Pseudo-Mathematics and Financial Charlatanism* — Bailey et al. (overfitting em backtests)
- *The Deflated Sharpe Ratio* — Bailey & López de Prado (ajuste ao múltiplo testing)

---

## 9. Custos Reais (2026)

### 9.1 Stack Mínimo Profissional

| Item | Custo | Notas |
|------|-------|-------|
| **SQX Professional** | ~$1.490–$2.490 | One-time; updates 1 ano incluídos |
| **QuantDataManager Pro** | Incluído no SQX Full | Se comprares só o QDM separado: verificar preço atual |
| **Tick Data Suite** (opcional) | ~$97–$197 | Só necessário se quiseres backtesting MT5 a 99% modelação separado do SQX |
| **VPS de execução MT5** | €20–50/mês | BeeksFX, QuantVPS, Vultr (NY/London) |
| **Hardware de geração** | €0 (usa PC existente) ou €50–150/mês (Hetzner dedicado) | PC i7 com 32 GB é suficiente para começar |
| **Cursos (opcional)** | $99–$390 | MasterClass da SQ Academy recomendado |
| **QuantAnalyzer** | Grátis (base) / verificar Pro | Análise de performance em live |

### 9.2 Custo Total Estimado — Primeiro Ano

| Cenário | Custo 1.º Ano |
|---------|--------------|
| **Mínimo** (SQX Starter + PC existente + VPS básico) | ~$1.500–$1.700 |
| **Recomendado** (SQX Pro + VPS execução + curso) | ~$2.000–$3.000 |
| **Profissional** (SQX Ultimate + servidor Hetzner + VPS + cursos) | ~$3.500–$5.500 |

**Renovação anos seguintes:**
- SQX Starter/Pro: ~$300/ano para updates
- SQX Ultimate: sem custo de renovação (lifetime)
- VPS execução: €240–600/ano
- Hetzner servidor (se usado): €600–1.800/ano

---

## 10. Resumo Executivo — 30/60/90 Dias

### 10.1 Top 5 Takeaways Acionáveis

1. **Dados primeiro, tudo depois.** Configura o QuantDataManager com Dukascopy tick data para os teus mercados alvo antes de gerar uma única estratégia. Dados com gaps ou timezone errado invalidam todo o trabalho.

2. **O teu filtro é mais importante que o gerador.** Qualquer pessoa gera 10.000 estratégias. Quem prospera é quem tem filtros rigorosos que deixam passar apenas as robustas. Investe tempo a definir os critérios de aprovação antes de começar.

3. **Walk-Forward Analysis não é opcional.** É o teste que mais se aproxima da realidade. Uma estratégia sem WFA não vai a live. Ponto.

4. **Separa máquina de geração de máquina de execução.** SQX a gerar a 100% CPU numa máquina com MT5 em live = trades perdidos e slippage. Usa dois ambientes distintos desde o início.

5. **Conta com 1–5 estratégias aprovadas por cada 10.000 geradas.** É um processo de funil, não uma máquina de dinheiro automática. A paciência e o rigor no processo é o que diferencia os traders profissionais.

---

### 10.2 Sequência Exata — Primeiros 30/60/90 Dias

#### Dias 1–10: Configuração e Aprendizagem

- [ ] Instalar SQX e QuantDataManager
- [ ] Descarregar dados Dukascopy para EURUSD, GBPUSD, XAUUSD (tick, 2003–presente)
- [ ] Verificar timezone e DST para o teu broker principal
- [ ] Fazer o curso **StrategyLab** (gratuito) + **Algo Wizard Essentials** ($99)
- [ ] Ler a documentação oficial: Workflow, Walk-Forward, Building Blocks
- [ ] Criar o primeiro projeto de teste no EURUSD H1 com configurações simples
- [ ] Gerar 500–1.000 estratégias como teste — observar o processo, não esperar resultados

#### Dias 11–30: Primeiro Workflow Real

- [ ] Definir os teus critérios de filtro (PF, trades, DD, stagnation)
- [ ] Configurar os building blocks: desativar os que causam overfit
- [ ] Bloquear OOS (30% dos dados) antes de qualquer geração para validação
- [ ] Correr geração overnight/weekend: 5.000–10.000 estratégias EURUSD H1
- [ ] Aplicar filtros automáticos — observar quantas sobrevivem (espera < 5%)
- [ ] Para as sobreviventes, correr Monte Carlo (200 sims) e Parameter Sensitivity
- [ ] Documentar os resultados — quantas passaram cada filtro?

#### Dias 31–60: Validação e Walk-Forward

- [ ] Para as estratégias que passaram Monte Carlo: correr Walk-Forward (30% OOS, 7 passes, rolling)
- [ ] Correr retests em dados diferentes (GBPUSD, slippage extra, timeframes adjacentes)
- [ ] Selecionar as estratégias finalistas (espera 5–20 de 10.000 geradas)
- [ ] Exportar para MT5 e compilar no MetaEditor — verificar erros de compilação
- [ ] Criar setfile com parâmetros de risco adequados
- [ ] Lançar em **demo** no broker real por 4 semanas
- [ ] Comparar resultados demo com backtest — divergências > 20% devem ser investigadas

#### Dias 61–90: Portfolio e Live Deployment

- [ ] Selecionar 3–5 estratégias que passaram a fase demo
- [ ] Usar Portfolio Master para verificar correlação entre estratégias
- [ ] Definir alocação de capital (equal weight como ponto de partida)
- [ ] Preparar VPS de execução (instalar MT5, copiar EAs)
- [ ] Lançar em live com **micro-lotes** (0.01) por 2 semanas para verificar execução real
- [ ] Escalar gradualmente após confirmação de execução correta
- [ ] Configurar alertas de performance e monitorização

---

### 10.3 Armadilhas a Evitar — Top 5

1. **Usar o OOS para ajustar filtros.** O erro mais comum e mais devastador. Uma vez que viste os dados OOS, eles deixam de ser OOS. Bloqueia-os no início e não os toques até à decisão final.

2. **Confundir um backtest bonito com uma estratégia robusta.** Um backtest perfeito (sem drawdowns, profit factor > 3) é quase sempre um sinal de overfit, não de qualidade. Sê desconfiado de resultados demasiado bons.

3. **Ir a live sem demo.** O spread real, a latência, as comissões do broker e os fills reais são sempre diferentes do backtest. Demo obrigatório, mesmo que seja "só mais um mês de atraso".

4. **Depender de uma única estratégia.** Estratégias morrem. Mercados mudam de regime. Qualquer sistema tem shelf-life. Constrói um portfolio de estratégias não correlacionadas desde o início.

5. **Gerar em dados curtos ou de má qualidade.** Dados com gaps, timezone errado ou período insuficiente (< 5 anos) produzem estratégias que parecem funcionar mas que colapsa à primeira divergência dos dados reais. Dados de qualidade não são opcionais.

---

## Fontes Consultadas

- [strategyquant.com/whatsnew/](https://strategyquant.com/whatsnew/) — Changelog oficial
- [strategyquant.com/blog/strategyquant-build-143-ai-that-builds-your-trading-strategies/](https://strategyquant.com/blog/strategyquant-build-143-ai-that-builds-your-trading-strategies/) — Build 143 AI features
- [roadmap.strategyquant.com/projects/sq4/roadmap](https://roadmap.strategyquant.com/projects/sq4/roadmap) — Roadmap oficial
- [strategyquant.com/pricing/](https://strategyquant.com/pricing/) — Preços oficiais
- [strategyquant.com/doc/strategyquant/walk-forward-optimization/](https://strategyquant.com/doc/strategyquant/walk-forward-optimization/) — WFA documentação
- [strategyquant.com/doc/strategyquant/building-blocks/](https://strategyquant.com/doc/strategyquant/building-blocks/) — Building blocks
- [strategyquant.com/blog/best-computer-for-strategyquant-vps-vs-dedicated-server-vs-desktop-comparison](https://strategyquant.com/blog/best-computer-for-strategyquant-vps-vs-dedicated-server-vs-desktop-comparison) — Hardware guide
- [newyorkcityservers.com/blog/strategyquant-review](https://newyorkcityservers.com/blog/strategyquant-review) — Review 2026
- [statoasis.com/post/strategyquant-x-review-the-no-code-way-to-build-trading-strategies](https://statoasis.com/post/strategyquant-x-review-the-no-code-way-to-build-trading-strategies) — Review prático
- [nononsensetrader.com/building-a-custom-eurusd-h1-project-in-strategyquant-x-step-by-step-logic-explained/](https://nononsensetrader.com/building-a-custom-eurusd-h1-project-in-strategyquant-x-step-by-step-logic-explained/) — Configuração EURUSD H1
- [sq.academy/](https://sq.academy/) — Cursos oficiais
- [jonathankinlay.com/2025/06/comprehensive-comparison-of-algorithmic-trading-platforms/](https://jonathankinlay.com/2025/06/comprehensive-comparison-of-algorithmic-trading-platforms/) — Comparação de plataformas
- [strategyquant.com/blog/historical-data-sources-quality-data-means-quality-backtest/](https://strategyquant.com/blog/historical-data-sources-quality-data-means-quality-backtest/) — Qualidade de dados
- [ftmo.com/en/blog/drawdowns/](https://ftmo.com/en/blog/drawdowns/) — Regras FTMO
- [strategyquant.com/blog/sq-ai-introduction/](https://strategyquant.com/blog/sq-ai-introduction/) — AI Wizard
- [strategyquant.com/quantdatamanager/](https://strategyquant.com/quantdatamanager/) — QuantDataManager

---

*Documento gerado em Maio 2026. Verifica preços e features actualizados em [strategyquant.com](https://strategyquant.com) — as condições comerciais podem ter mudado.*

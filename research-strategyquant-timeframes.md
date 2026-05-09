# StrategyQuant X — Guia Prático por Timeframe e Combinações Multi-Timeframe

> **Objetivo:** Guia operacional para gerar e otimizar EAs em SQX nos timeframes M15, M30, H1 e H4, e nas combinações M15+M30 e H1+H4.
> **Última atualização:** Maio 2026
> **Idioma:** Português de Portugal

---

## Índice

1. [M15 — 15 Minutos](#m15--15-minutos)
2. [M30 — 30 Minutos](#m30--30-minutos)
3. [H1 — 1 Hora](#h1--1-hora)
4. [H4 — 4 Horas](#h4--4-horas)
5. [Multi-Timeframe: M15 + M30](#multi-timeframe-m15--m30)
6. [Multi-Timeframe: H1 + H4](#multi-timeframe-h1--h4)
7. [Tabela-Resumo Comparativa](#tabela-resumo-comparativa)

---

## M15 — 15 Minutos

### 1. Caraterísticas do Timeframe

| Atributo | Detalhe |
|---|---|
| Ruído vs tendência | Elevado nível de ruído; tendências de curta duração e sujeitas a reversão rápida |
| Comportamento dominante | Mean reversion intraday, breakout de sessão, scalping estrutural |
| Mercados mais adequados | Pares de forex majors com liquidez elevada (EURUSD, GBPUSD, USDJPY); XAUUSD em sessões específicas (verificar) |
| Índices | US30, NAS100 durante sessão de Nova Iorque |
| Sessões mais produtivas | Abertura de Londres (07:00–10:00 UTC) e sobreposição Londres/Nova Iorque (13:00–16:00 UTC); a sessão asiática tende a produzir menos oportunidades de breakout mas mais mean reversion |

**Contexto:** O M15 é o timeframe mais baixo com viabilidade prática comprovada em SQX. Abaixo deste (M5, M1) os custos de transação destroem a vantagem estatística na maioria dos instrumentos. A comunidade SQX confirma que M15 produz mais trades mas com win rate tipicamente mais baixo do que timeframes superiores.

> Fonte: forum.strategyquant.com — "Minimum number of trades - different timeframes"; forum.strategyquant.com — "problem with create strategies on lower timeframe"

### 2. Configuração do Builder no SQX

#### Building blocks recomendados

| Categoria | Blocos |
|---|---|
| Indicadores de momentum | RSI (período 5–14), Stochastics (5,3,3 ou 14,3,3), CCI (14–20) |
| Indicadores de volatilidade | ATR (14), Bollinger Bands (20, 2.0) |
| Preço | Close, Open, High, Low; Heiken Ashi Close para filtro de tendência |
| Operadores de tempo | Bar Hour, Bar Day Of Week (filtrar sexta-feira tarde e domingo) |
| Operadores de condição | Crosses Above/Below, Is Lower/Higher For X Bars, % Rank |
| Tipo de entrada | Limit orders (mean reversion); Stop orders (breakout de sessão) |
| Tipo de saída | ATR-based SL/TP; Fixed pips SL com TP a 1.5–2.5x o SL |

#### Building blocks a evitar

| Bloco | Razão |
|---|---|
| Moving Averages com período muito longo (>100) | Demasiado lentos para captar movimentos de M15; aumentam graus de liberdade sem benefício estatístico |
| Volume-based indicators no forex | Volume no forex spot não é fidedigno; usar apenas em instrumentos com volume real (futuros, indices) |
| Indicadores com muitos parâmetros (MACD, Ichimoku) | Aumentam risco de overfit; cada parâmetro é um grau de liberdade extra |
| Time filters muito específicos (hora exata + dia exato) | Overfit clássico: a estratégia ajusta-se a padrões que não se repetem |
| Trailing stops complexos | Em M15, o ruído ativa frequentemente o trailing antes do objetivo; preferir TP fixo |

#### Tipo de entrada mais robusto

Mean reversion com **limit orders**: aguardar pullback de 0.5–1.0 ATR e entrar em sentido contrário. Evitar market orders em M15 porque o spread representa proporcionalmente mais neste timeframe.

#### Tipo de saída mais robusto

**ATR-based SL/TP** com rácio fixo (1:1.5 a 1:2.5). Saída baseada em tempo (time exit) como fallback após N barras sem atingir objetivo.

> Fonte: nononsensetrader.com — "Strategy Quant Building Block Settings"; strategyquant.com/blog — "Building mean-reversion strategies using templates and limit orders"

### 3. Parâmetros de Geração

| Parâmetro | Valor recomendado | Notas |
|---|---|---|
| Período in-sample | 6–8 anos (ex: 2015–2022) | Menos de 5 anos insuficiente para M15; mais de 10 anos inclui regimes de mercado muito distintos |
| OOS reservado | 25–33% do período total, fora do IS | Ex: IS 2015–2020, OOS 2020–2022, 2.º OOS 2022–2023 |
| Mínimo de trades (IS) | 300–500 trades no período IS | 30 trades/ano como mínimo absoluto |
| Mínimo de trades (OOS) | 100 trades no período OOS | Abaixo disto os resultados OOS não são estatisticamente válidos |
| Spread realista | EURUSD: 1.5–2 pips; GBPUSD: 2–3 pips; XAUUSD: 25–35 pips (verificar com o teu broker) | Usar valores acima da média para simular alargamento em eventos |
| Slippage | 1–2 pips (forex majors); 5–8 pips (XAUUSD) | Nunca usar slippage zero em M15 |
| Fitness function recomendada | **Profit Factor** como primário; Return/Max Drawdown como secundário | Pode-se usar o "NNFF" (Net Profit / Max DD normalizado) da codebase SQX |
| Filtros de pré-validação | PF > 1.3; Ret/DD > 1.5; Trades > 200; Win% > 40% | Estes são filtros de geração, não de seleção final |
| Stagnation máxima | < 20–25% dos trades totais sem novo máximo de equity | Protege contra curvas de equity com longas estagnações |

> Fonte: forum.strategyquant.com — "Optimal settings for strategy generation"; nononsensetrader.com — "Chapter 4: Architecting Your Edge"

### 4. Otimização

#### Walk-Forward

| Parâmetro | Valor M15 |
|---|---|
| IS/OOS ratio | 75/25 ou 80/20 |
| Janela IS | 12–18 meses |
| Janela OOS | 3–4 meses |
| Número de passes | 5–8 passes no Walk-Forward Matrix |
| OOS % a testar no WFM | 20%, 30% (usar Walk-Forward Matrix com várias combinações) |

**Regra prática:** usar o Walk-Forward Matrix (WFM) em vez do Walk-Forward simples. O WFM cobre múltiplas combinações IS/OOS e dá uma imagem mais completa da estabilidade.

#### Parâmetros a otimizar

- SL e TP (em pips ou múltiplos de ATR) — otimizar dentro de um intervalo estreito
- Períodos dos indicadores principais (RSI, ATR) — verificar plateau de estabilidade
- Filtro de hora (Bar Hour) — se usado, testar robustez com e sem

#### Parâmetros a NÃO otimizar (risco de overfit)

- Combinações específicas de dia + hora (curva-fitting)
- Número de condições de entrada (manter entre 1 e 3)
- Parâmetros com < 20 trades de diferença entre os extremos do range

> Fonte: strategyquant.com — "Walk-Forward Matrix"; strategyquant.com/forum — "Finding Robust and High-performing strategies"

### 5. Money Management Adequado

| Elemento | M15 |
|---|---|
| SL típico | 15–40 pips (forex majors); 80–150 pips (XAUUSD) |
| TP típico | 20–80 pips (forex majors) — rácio 1:1.5 a 1:2.5 |
| Position sizing | % de risco fixo por trade (0.5–1% por trade) — mais estável que lots fixo |
| ATR-based SL | SL = 1.0–1.5 × ATR(14) — adapta à volatilidade do momento |
| Alternativa | Fixed lots para testes iniciais; mudar para % de risco antes de live |

**Nota prop firm:** Para desafios FTMO (max DD 10%, daily loss 5%), um SL de 40 pips com 1% de risco por trade em conta de 100k = risco de 1000 USD por trade. Verificar sempre o risco em dólares absolutos, não só em percentagem.

### 6. Performance Esperada (Realista)

| Métrica | Valor realista |
|---|---|
| Trades por mês | 15–40 trades/mês (estratégias filtradas) |
| Profit factor (IS) | 1.3–1.7 |
| Profit factor (OOS) | 1.1–1.5 (degradação de 10–20% é normal) |
| Max DD esperado | 10–20% do equity |
| Win rate típico | 40–55% |
| Longevidade | 6–18 meses antes de necessitar de revisão (verificar) |

### 7. Armadilhas Específicas do M15

1. **Overfit de sessão:** A estratégia funciona só numa janela horária específica. Testar sempre com e sem filtro de hora.
2. **Spread eating returns:** Em M15, SL de 15 pips com spread de 2 pips representa 13% do SL. Usar spreads realistas ou acima da média na geração.
3. **Low trade count no OOS curto:** Com janelas OOS de 3 meses, podem existir apenas 30–50 trades — pouco para validação estatística robusta.
4. **Reoptimização frequente exigida:** Estratégias M15 degradam mais rapidamente; planeiam reoptimização a cada 6–12 meses.
5. **Slippage ignorado:** Em M15 com entradas em breakout, o slippage pode ser 1–3 pips — significativo em relação ao SL.

---

## M30 — 30 Minutos

### 1. Caraterísticas do Timeframe

| Atributo | Detalhe |
|---|---|
| Ruído vs tendência | Ruído moderado; equilíbrio entre sinais rápidos e fiabilidade |
| Comportamento dominante | Breakout de sessão, momentum intraday, mean reversion moderada |
| Mercados mais adequados | EURUSD, GBPUSD, USDJPY, XAUUSD; Indices (SP500, NAS100) em abertura de NY |
| Sessões mais produtivas | Londres (08:00–12:00 UTC), sobreposição LDN/NY (13:00–17:00 UTC) |

**Contexto:** O M30 é frequentemente apontado como o "ponto ideal" entre frequência de trades e qualidade do sinal na comunidade SQX. Menos ruidoso que M15, mais trades que H1. A equipa SQX e utilizadores com PC de desempenho médio são frequentemente aconselhados a usar M30 como timeframe principal.

> Fonte: forum.strategyquant.com — "Recommended Initial Data period for Building"

### 2. Configuração do Builder no SQX

#### Building blocks recomendados

| Categoria | Blocos |
|---|---|
| Indicadores de tendência | EMA (20, 50, 100), SMA (20, 50), Heiken Ashi |
| Indicadores de momentum | RSI (7–14), CCI (20), Stochastics (14,3,3) |
| Indicadores de volatilidade | ATR (14), Bollinger Bands (20, 2.0–2.5) |
| Preço | Close, Open, High, Low; Daily High/Low para contexto |
| Operadores de tempo | Bar Hour, Bar Day Of Week |
| Operadores de condição | Crosses Above/Below, Is Rising/Falling, Above/Below MA |
| Tipo de entrada | Market e Stop orders para breakout; Limit orders para mean reversion |
| Tipo de saída | ATR SL/TP; Time-based exit como fallback |

#### Building blocks a evitar

| Bloco | Razão |
|---|---|
| Indicadores com período > 200 | Sobresuavização; sinal aparece demasiado tarde para M30 |
| Volume (no forex) | Dados de volume no forex spot são pouco fidedignos |
| Múltiplos indicadores de momentum em simultâneo | RSI + Stoch + CCI em conjunto = overfit de "confirmação cruzada" |
| Filtros de minuto exato | Irrelevante e overfit para M30 |

#### Tipo de entrada mais robusto

**Breakout de sessão com filtro de tendência diário:** entrada em stop acima/abaixo do máximo/mínimo das primeiras N barras da sessão europeia. Alternativamente, mean reversion com Bollinger Bands em contexto de mercado lateral.

#### Tipo de saída mais robusto

**ATR-based SL/TP** (SL = 1.0–1.5 × ATR, TP = 1.5–2.5 × ATR). Time exit após 8–16 barras como proteção adicional.

> Fonte: strategyquant.com/shared — "Free Strategy GOLD BREAK for XAUUSD M30"; nononsensetrader.com — "Strategy Quant Building Block Settings"

### 3. Parâmetros de Geração

| Parâmetro | Valor recomendado | Notas |
|---|---|---|
| Período in-sample | 7–10 anos (ex: 2013–2022) | 8 anos é valor padrão comum na comunidade |
| OOS reservado | 25–33% do total | IS: 2013–2020; OOS: 2020–2022; 2.º OOS: 2022–2024 |
| Mínimo de trades (IS) | 250–400 trades | 30 trades/ano mínimo absoluto |
| Mínimo de trades (OOS) | 80–120 trades | |
| Spread realista | EURUSD: 1.5–2 pips; GBPUSD: 2–3 pips; XAUUSD: 30–40 pips | Adicionar 30–50% acima do spread habitual do broker |
| Slippage | 1–2 pips (forex majors); 5–10 pips (XAUUSD) | |
| Fitness function recomendada | Profit Factor ou Return/Max Drawdown | |
| Filtros de pré-validação | PF > 1.3; Ret/DD > 1.5; Trades > 200; Win% > 40% | |
| Stagnation máxima | < 20% dos trades sem novo equity high | |

### 4. Otimização

#### Walk-Forward

| Parâmetro | Valor M30 |
|---|---|
| IS/OOS ratio | 75/25 ou 80/20 |
| Janela IS | 18–24 meses |
| Janela OOS | 4–6 meses |
| Número de passes | 5–8 passes |
| OOS % WFM | 20%, 30% |

#### Parâmetros a otimizar
- SL e TP em ATR ou pips
- Períodos de indicadores principais
- Filtro de sessão (Bar Hour range)

#### Parâmetros a NÃO otimizar
- Dia da semana específico (sem validação cruzada)
- Número de condições lógicas na entrada
- Múltiplos parâmetros de indicadores ao mesmo tempo (otimizar um de cada vez)

### 5. Money Management Adequado

| Elemento | M30 |
|---|---|
| SL típico | 25–60 pips (forex majors); 100–200 pips (XAUUSD) |
| TP típico | 40–120 pips — rácio 1:1.5 a 1:2.5 |
| Position sizing | % de risco fixo (0.5–1% por trade) ou ATR-based |
| Fixed lots | Apenas para testes iniciais no builder |

### 6. Performance Esperada (Realista)

| Métrica | Valor realista |
|---|---|
| Trades por mês | 8–20 trades/mês |
| Profit factor (IS) | 1.3–1.8 |
| Profit factor (OOS) | 1.1–1.6 |
| Max DD esperado | 10–18% |
| Win rate típico | 42–58% |

### 7. Armadilhas Específicas do M30

1. **Overfit de sessão parcial:** Estratégias que funcionam só durante a abertura de Londres — testar sempre robustez cross-sessão.
2. **Confundir com H1:** M30 e H1 partilham muitos indicadores; testar sempre a robustez cross-timeframe (se a estratégia M30 sobrevive num retest em H1 e M15, é sinal positivo).
3. **Excesso de condições:** Com M30, é tentador adicionar mais condições para "filtrar" bad trades. Cada condição extra é overfit.
4. **Dados de tick vs OHLC:** Para M30, backtesting em dados de minuto é suficiente; tick data não é necessário como no M5.

---

## H1 — 1 Hora

### 1. Caraterísticas do Timeframe

| Atributo | Detalhe |
|---|---|
| Ruído vs tendência | Ruído baixo a moderado; tendências intraday a multiday bem definidas |
| Comportamento dominante | Trend following, breakout diário, mean reversion controlada |
| Mercados mais adequados | Todos os majors forex; XAUUSD; Índices (SP500, NAS100, DE40); Futuros (verificar) |
| Sessões mais produtivas | Londres e NY; menos relevante para H1 porque a barra já agrega várias horas |

**Contexto:** H1 é o timeframe mais frequentemente referenciado na comunidade SQX como o "equilíbrio ideal". Produz estratégias com suficiente frequência de trades para validação estatística e menor sensibilidade a slippage/spread do que timeframes inferiores. É o timeframe padrão recomendado no material oficial da StrategyQuant.

> Fonte: nononsensetrader.com — "Chapter 4: Architecting Your Edge"; strategyquant.com — "Strategy Building Process (forex)"

### 2. Configuração do Builder no SQX

#### Building blocks recomendados

| Categoria | Blocos |
|---|---|
| Indicadores de tendência | EMA (20, 50, 100, 200), SMA, Heiken Ashi Close/Open |
| Indicadores de momentum | RSI (7–21), CCI (14–20), %B (Bollinger %B) |
| Indicadores de volatilidade | ATR (14), Bollinger Bands (20, 2.0), Keltner Channel |
| Preço | Close, High, Low, Open; Daily High (DH), Daily Low (DL), Session High (SH), Session Low (SL) |
| Operadores de tempo | Bar Hour, Bar Day Of Week |
| Operadores de condição | Crosses Above/Below, Is Rising/Falling (para tendência), Above/Below MA, % Rank |
| Tipo de entrada | Market orders (trend following); Limit orders (mean reversion e pullback) |
| Tipo de saída | ATR-based SL/TP; trailing stop simples; time exit como fallback |

#### Building blocks a evitar

| Bloco | Razão |
|---|---|
| Volume (no forex spot) | Pouco fidedigno; usar só em instrumentos com volume real |
| Indicadores altamente complexos (Ichimoku, múltiplas médias simultâneas) | Excesso de parâmetros = overfit |
| Filtros de minuto dentro da barra H1 | Não têm sentido num timeframe de 1 hora |
| Períodos de indicador muito curtos (<3) | Demasiado reativos; sinal = ruído em H1 |

#### Tipo de entrada mais robusto

**Pullback em tendência:** entrada após recuo de 0.5–1 ATR em direção à EMA, com confirmação de momentum (RSI não em extremo contrário). Breakout acima/abaixo do máximo/mínimo diário também é robusto.

#### Tipo de saída mais robusto

**ATR-based SL/TP** com rácio 1:2 como base. Mean reversion: saída ao regresso à EMA. Time exit após 10–20 barras.

### 3. Parâmetros de Geração

| Parâmetro | Valor recomendado | Notas |
|---|---|---|
| Período in-sample | 8–10 anos (ex: 2012–2020 ou 2014–2022) | Mínimo 6 anos |
| OOS reservado | 25–33% do total | Ex: IS 2012–2018, OOS 2018–2021, 2.º OOS 2021–2023 |
| Mínimo de trades (IS) | 200–400 trades | No caso H1, 200+ trades é o padrão da comunidade; 400+ é mais conservador |
| Mínimo de trades (OOS) | 50–100 trades | |
| Spread realista | EURUSD: 1.5–2 pips; GBPUSD: 2–3 pips; XAUUSD: 25–40 pips | Em H1, o spread tem menos impacto percentual que em M15 |
| Slippage | 1 pip (forex majors); 3–5 pips (XAUUSD) | |
| Fitness function recomendada | Profit Factor; ou Return/Max Drawdown (anualizado) | Usar PF > 1.3 como floor; Ret/DD > 2.0 como objetivo |
| Filtros de pré-validação | PF > 1.3; Ret/DD > 1.5; Trades > 200; Win% > 35%; Stagnation < 20% | |

> Fonte: nononsensetrader.com — "Building a Custom EURUSD H1 Project in StrategyQuant X" (IS 2009–2015; OOS 2015–2018; Future OOS 2018–2022)

### 4. Otimização

#### Walk-Forward

| Parâmetro | Valor H1 |
|---|---|
| IS/OOS ratio | 75/25 ou 80/20 |
| Janela IS | 24–36 meses |
| Janela OOS | 6–9 meses |
| Número de passes | 5–8 passes |
| OOS % WFM | 20%, 30%, 40% — usar Walk-Forward Matrix |

#### Parâmetros a otimizar
- SL e TP (range estreito, 20–30 valores)
- Período ATR (10–20)
- Período das médias móveis principais
- Nível de RSI (entry e exit)

#### Parâmetros a NÃO otimizar
- Hora do dia (se o edge depende só da hora, não é robusto)
- Número de condições de entrada
- Parâmetros que afetam < 10% dos trades

**Nota:** A análise da estabilidade de parâmetros (Parameter Permutation no SQX) é especialmente importante para H1. Verificar que a zona lucrativa é uma "plataforma plana" e não um pico isolado.

> Fonte: strategyquant.com — "Walk-Forward Matrix"; forum.strategyquant.com — "Finding Robust and High-performing strategies"

### 5. Money Management Adequado

| Elemento | H1 |
|---|---|
| SL típico | 40–100 pips (forex majors); 200–400 pips (XAUUSD) |
| TP típico | 60–200 pips — rácio 1:1.5 a 1:3 |
| Position sizing | % de risco fixo (0.5–1% por trade); ATR-based também robusto |
| Trailing stop | Possível em H1, mas testar robustez — frequentemente underperforma vs TP fixo |

### 6. Performance Esperada (Realista)

| Métrica | Valor realista |
|---|---|
| Trades por mês | 4–12 trades/mês (por estratégia individual) |
| Profit factor (IS) | 1.3–1.9 |
| Profit factor (OOS) | 1.1–1.7 |
| Max DD esperado | 8–20% |
| Win rate típico | 38–55% |
| Longevidade | 12–24 meses antes de revisão (verificar) |

**Nota prop firm:** H1 é adequado para prop firms. Com 4–12 trades/mês, o trader tem controlo sobre o drawdown diário. A janela de 30 dias de um desafio FTMO pode não gerar trades suficientes para atingir o objetivo de lucro — considerar portfólio de 3–5 estratégias H1.

### 7. Armadilhas Específicas do H1

1. **Trade count baixo:** Com filtros agressivos, algumas estratégias H1 geram apenas 2–3 trades/mês. Abaixo de 4 trades/mês, um portfólio requer várias estratégias ou instrumentos.
2. **Sobreotimização do SL/TP:** O SL/TP em pips tende a overfit ao histórico. Preferir ATR-based para robustez.
3. **Correlação intra-portfólio:** Estratégias H1 no EURUSD e GBPUSD tendem a correlacionar. Verificar correlação antes de combinar em portfólio.
4. **Robustez cross-timeframe:** Testar sempre a estratégia H1 em M30 e H4 — se o PF cair drasticamente, o edge pode ser um artefacto do timeframe.

---

## H4 — 4 Horas

### 1. Caraterísticas do Timeframe

| Atributo | Detalhe |
|---|---|
| Ruído vs tendência | Ruído muito baixo; tendências multiday e swing bem definidas |
| Comportamento dominante | Trend following swing, breakout estrutural, posições de 1–5 dias |
| Mercados mais adequados | Todos os majors forex; XAUUSD (excelente para swing); índices; pares exóticos (verificar) |
| Sessões | Irrelevante — a barra H4 abrange várias sessões |

**Contexto:** H4 produz estratégias com baixo número de trades mas alta qualidade de sinal. É mais resistente a overfit do que timeframes inferiores porque há menos dados históricos (menos oportunidades de fitting). A geração de estratégias é mais lenta em termos computacionais do que H1 ou M30 por causa dos dados mais escassos, mas cada backtest é mais rápido. Utilizadores de PC lento encontram em H4 (e D1) uma alternativa viável.

> Fonte: forum.strategyquant.com — "H1, H4, D"; forum.strategyquant.com — "Recommended Initial Data period for Building"

### 2. Configuração do Builder no SQX

#### Building blocks recomendados

| Categoria | Blocos |
|---|---|
| Indicadores de tendência | EMA (20, 50, 100, 200), SMA, HalfTrend, Heiken Ashi |
| Indicadores de momentum | RSI (14–21), MACD (12,26,9 — com cuidado), CCI (14–20) |
| Indicadores de volatilidade | ATR (14), Bollinger Bands (20, 2.0–2.5) |
| Preço | Close, High, Low; Daily High/Low; Session High/Low; Weekly Close/High/Low (WC, WH, WL) |
| Operadores de condição | Is Rising/Falling, Above/Below MA, Crosses Above/Below, Greater Than For X Bars |
| Operadores de tempo | Bar Day Of Week (filtrar weekend gap); Bar Day Of Month (verificar) |
| Tipo de entrada | Market e Stop orders (breakout de estrutura); Limit orders (pullback em tendência) |
| Tipo de saída | ATR-based SL/TP (SL = 1.5–2.0 × ATR); trailing stop ATR; time exit após 5–10 barras |

#### Building blocks a evitar

| Bloco | Razão |
|---|---|
| Indicadores de muito curto prazo (RSI período 3–5) | Demasiado reativos para H4; overfit a movimentos de algumas barras |
| Filtros de hora (Bar Hour) | Sem sentido em H4 — cada barra já cobre 4 horas |
| Volume no forex | Pouco fidedigno |
| Excessivas condições de tempo | Uma estratégia H4 não precisa de mais de 1 filtro temporal |

#### Tipo de entrada mais robusto

**Breakout acima/abaixo de estrutura** (máximo das últimas N barras) com confirmação de tendência via EMA. Alternativamente, **pullback para EMA50 ou EMA100** com RSI não em extremo contrário.

#### Tipo de saída mais robusto

**ATR SL/TP** com rácio 1:2 a 1:3. Trailing stop ATR (2×ATR) para capturar extensões de tendência.

### 3. Parâmetros de Geração

| Parâmetro | Valor recomendado | Notas |
|---|---|---|
| Período in-sample | 10–15 anos (ex: 2008–2020) | Com menos trades por barra, precisam-se mais anos para validação |
| OOS reservado | 25–30% do total | Ex: IS 2008–2016, OOS 2016–2019, 2.º OOS 2019–2022 |
| Mínimo de trades (IS) | 100–200 trades | Em H4, 100 trades em 10 anos são aceitáveis (~10/ano) |
| Mínimo de trades (OOS) | 30–50 trades | Mínimo absoluto para significância estatística |
| Spread realista | EURUSD: 2 pips; GBPUSD: 3 pips; XAUUSD: 35–50 pips | Em H4, usar spread acima da média porque há menos trades — cada spread conta mais |
| Slippage | 1–2 pips (forex majors); 5–10 pips (XAUUSD) | |
| Fitness function recomendada | Return/Max Drawdown (anualizado); PF como secundário | Ret/DD captura melhor a qualidade de swing que o PF isolado |
| Filtros de pré-validação | PF > 1.3; Ret/DD > 1.0; Trades > 80; Stagnation < 25% | Thresholds ligeiramente mais baixos pelo menor número de trades |

### 4. Otimização

#### Walk-Forward

| Parâmetro | Valor H4 |
|---|---|
| IS/OOS ratio | 75/25 ou 70/30 |
| Janela IS | 36–48 meses |
| Janela OOS | 9–12 meses |
| Número de passes | 4–6 passes (dados mais escassos que H1) |
| OOS % WFM | 25%, 30% |

**Aviso:** Com apenas 100–150 trades no IS, o número de passes disponíveis é limitado. Se cada janela IS tem <30 trades, os resultados de otimização não são estatisticamente válidos.

#### Parâmetros a otimizar
- SL e TP (múltiplos de ATR, range estreito: 1.0, 1.5, 2.0, 2.5, 3.0)
- Período ATR e período das médias principais
- N barras do filtro de breakout

#### Parâmetros a NÃO otimizar
- Dia da semana específico (sem contexto fundamental)
- Período de indicador muito granular (cada unidade = muito poucos trades adicionais)

### 5. Money Management Adequado

| Elemento | H4 |
|---|---|
| SL típico | 80–200 pips (forex majors); 400–800 pips (XAUUSD) |
| TP típico | 150–500 pips — rácio 1:2 a 1:3.5 |
| Position sizing | % de risco fixo (0.5–1% por trade); ATR-based para volatilidade variável |
| Trailing stop | Mais eficaz em H4 do que em timeframes inferiores — captura extensões de tendência |

### 6. Performance Esperada (Realista)

| Métrica | Valor realista |
|---|---|
| Trades por mês | 2–6 trades/mês (por estratégia individual) |
| Profit factor (IS) | 1.4–2.2 |
| Profit factor (OOS) | 1.2–2.0 |
| Max DD esperado | 8–15% |
| Win rate típico | 40–60% |
| Longevidade | 18–36 meses antes de revisão (verificar) |

**Nota prop firm:** H4 é problemático para prop firms com prazo de 30 dias (ex: FTMO). Com 2–4 trades/mês, é difícil atingir objetivos de lucro no prazo. Melhor para contas funded sem prazo limitado. Combinar com H1 ou M30 no mesmo portfólio para garantir atividade suficiente.

### 7. Armadilhas Específicas do H4

1. **Poucos trades para validação:** 100 trades em 10 anos pode parecer pouco, mas é estatisticamente defensável se a estratégia for simples (< 4 parâmetros).
2. **Weekend gap:** Usar filtro "Bar Day Of Week" para não entrar no final de sexta-feira; o gap de fim de semana em H4 pode ativar SLs.
3. **Custo de oportunidade:** Longos períodos sem trades são psicologicamente difíceis em live; ter estratégias de timeframes inferiores em paralelo.
4. **Falsa robustez:** Estratégias H4 com PF > 2.0 podem parecer muito robustas mas ter apenas 80–100 trades — verificar se o resultado é estatisticamente significativo.
5. **Drawdown em pips absolutos:** Um SL de 150 pips × muitos trades simultâneos = DD muito maior do que em H1 com os mesmos pares.

---

## Multi-Timeframe: M15 + M30

### 1. Lógica da Combinação

O M15 é o **timeframe de entrada** (sinais precisos, frequência alta), e o M30 é o **timeframe de filtro** (contexto de tendência, redução de entradas contra-tendência). A lógica é: apenas entrar no M15 quando o M30 confirma a direção.

**Por que M15 + M30 e não M15 + H1?** A proximidade de escala entre M15 e M30 significa que o filtro M30 reflete o mesmo contexto intraday sem o ruído do M15, mas sem perder demasiados sinais pela distância de escala. M15 + H1 é também uma combinação válida, mas mais restritiva.

### 2. Como Configurar no SQX

No Builder, em "**What to Build**" > "**Additional Charts**":

1. **Chart principal:** M15 (timeframe de entrada)
2. **Chart secundário (subchart):** M30 (timeframe de filtro)
3. **Condições no chart principal (M15):** 1–3 condições de entrada
4. **Condições no subchart (M30):** 1–2 condições de filtro (manter mínimo)

**Configuração de condições recomendada:**
- M15 conditions: min 1, max 3
- M30 subchart conditions: min 1, max 1 (forçar sempre a presença do filtro)

**Blocos típicos para o subchart M30:**
- Close > EMA(50) no M30 — confirmar tendência de alta
- RSI(14) no M30 > 50 — confirmar momentum positivo
- Heiken Ashi Close > Heiken Ashi Open no M30 — barra HA de alta

**Importante no SQX:** os indicadores do subchart são referenciados com prefixo do subchart. Verificar na documentação SQX como se define o símbolo e timeframe do subchart (campo "Symbol" e "Timeframe" nas definições do Additional Chart).

> Fonte: strategyquant.com — "Master Multi-Chart & Time Frame Strategies in StrategyQuant"; strategyquant.com/forum — "Can an EA work with multiple timeframe?"

### 3. Building Blocks Específicos por Papel

| Papel | Timeframe | Blocos recomendados |
|---|---|---|
| Entrada | M15 | RSI crosses (oversold/overbought), Bollinger Band touches, ATR breakout, Stochastics crossover |
| Filtro de tendência | M30 | EMA200 direction, Heiken Ashi color, RSI >/<50, CCI >/<0 |
| Filtro de momentum | M30 | % Rank, Is Rising/Falling para EMA |
| Exit | M15 | ATR-based SL/TP, Time exit |

### 4. Vantagens vs Single-Timeframe

- **Menos trades falsos:** O filtro de tendência M30 elimina entradas contra a tendência intraday predominante.
- **Melhor rácio Win/Loss:** A seleção de contexto aumenta a qualidade dos trades, mesmo que reduza a quantidade.
- **Robustez acrescida:** Uma estratégia que funciona em dois timeframes relacionados é mais resistente a overfit.
- **Adequado para prop firms:** Menos trades maus = menor drawdown diário = mais fácil cumprir regras de drawdown diário (ex: FTMO 5%).

### 5. Desvantagens / Quando Não Vale a Pena

- **Complexidade computacional:** Backtesting é ~2× mais lento que single-timeframe.
- **Menos trades:** O filtro M30 pode eliminar 30–50% dos sinais do M15 — verificar que o número mínimo de trades ainda é atingido.
- **Overfitting de alinhamento:** Se o filtro M30 é muito específico (ex: RSI entre 48 e 55), a combinação é overfit.
- **Dificuldade de debugging:** Quando a estratégia falha em live, é mais difícil perceber se o problema está no M15 ou no M30.
- **Quando não usar:** Se já se tem uma estratégia M15 robusta com PF > 1.5 e 400+ trades, adicionar filtro M30 pode não melhorar — testar antes de adotar.

### 6. Exemplo Prático Conceptual

**Estratégia: EURUSD M15+M30 Mean Reversion com Filtro de Tendência**

- **Filtro de tendência (M30):** Close > EMA(100) no M30. Só entrar long quando o preço está acima da média de 100 períodos no M30.
- **Sinal de entrada (M15):** RSI(7) desce abaixo de 30 (sobrevenda) e cruza de volta acima de 30 — sinal de recuperação de sobrevenda.
- **Ordem de entrada:** Limit order 0.5 × ATR(14) abaixo do Close atual no M15.
- **Stop Loss:** 1.2 × ATR(14) abaixo da entrada.
- **Take Profit:** 2.0 × ATR(14) acima da entrada.
- **Exit adicional:** Time exit após 16 barras M15 se nenhum dos targets for atingido.
- **Filtro de sessão:** Não entrar entre 22:00 e 07:00 UTC (sessão asiática de menor liquidez no EURUSD).

*Resultado esperado: 8–15 trades/mês, PF 1.3–1.6, Max DD < 12%.*

---

## Multi-Timeframe: H1 + H4

### 1. Lógica da Combinação

O H1 é o **timeframe de entrada** (precisão, timing), e o H4 é o **timeframe de contexto estrutural** (tendência de swing, regime de mercado). Esta combinação é considerada uma das mais robustas na comunidade SQX para forex e XAUUSD.

**Por que H1 + H4?** O H4 define a "estrutura" do mercado (se está em tendência ou lateral), e o H1 procura o timing de entrada dentro dessa estrutura. A relação 1:4 entre timeframes é um rácio natural que permite ao filtro ser suficientemente distante para ser útil mas não tão distante que perde relevância intraday.

> Fonte: strategyquant.com/blog — "How to Build Multi-Time Frame Strategies (H1 + D1 Filter)"; nononsensetrader.com — "Building a Custom EURUSD H1 Project"

### 2. Como Configurar no SQX

No Builder, em "**What to Build**" > "**Additional Charts**":

1. **Chart principal:** H1 (timeframe de entrada)
2. **Chart secundário (subchart):** H4 (timeframe de filtro)
3. **Condições no chart principal (H1):** 1–3 condições
4. **Condições no subchart (H4):** 1–1 condição obrigatória (definir min=1, max=1 para garantir filtro sempre presente)

**Configuração reportada pelo material oficial SQX para H1+D1 (extensível a H1+H4):**
- Main chart (H1): conditions 0–2
- Subchart (H4): conditions 1–1

**Blocos típicos para o subchart H4:**
- Close > EMA(50) no H4 — tendência de alta
- Heiken Ashi Open < Heiken Ashi Close no H4 — barra HA de alta (contexto bull)
- RSI(14) no H4 > 50 — momentum positivo
- ADX(14) no H4 > 20 — mercado em tendência (verificar disponibilidade no SQX)

> Fonte: strategyquant.com/blog — "How to Build Multi-Time Frame Strategies (H1 + D1 Filter)"; youtube.com — "How to Build Multi-Time-Frame Strategies in StrategyQuant (H1 + D1 Filter)"

### 3. Building Blocks Específicos por Papel

| Papel | Timeframe | Blocos recomendados |
|---|---|---|
| Sinal de entrada | H1 | RSI crosses, BB band touches, ATR breakout de sessão, Stoch crossover, EMA cross |
| Filtro de tendência | H4 | EMA50/100/200 direction, Heiken Ashi color, RSI >/<50, Close vs EMA(100) |
| Filtro de regime | H4 | Is Rising/Falling para EMA(50); % Rank de longo prazo |
| Exit | H1 | ATR SL/TP, Trailing ATR, Time exit (10–20 barras H1) |

### 4. Vantagens vs Single-Timeframe

- **Redução de drawdown:** O filtro H4 evita entrar contra tendências de swing bem estabelecidas.
- **Maior PF no OOS:** Estratégias H1+H4 tendem a ter menor degradação no OOS do que H1 simples, porque o filtro elimina entradas em regimes de mercado adversos.
- **Adequação universal:** Funciona bem em EURUSD, GBPUSD, XAUUSD e índices.
- **Compatibilidade com prop firms:** 4–10 trades/mês com controlo de drawdown — compatível com regras FTMO.

### 5. Desvantagens / Quando Não Vale a Pena

- **Backtesting mais lento:** ~2–3× mais lento que H1 single.
- **Alinhamento raro em mercados laterais:** Quando o H4 está em consolidação, o filtro pode bloquear quase todos os sinais H1.
- **Complexidade de exportação:** Ao exportar para MT5, verificar que o EA carrega corretamente os dados do H4 (timeframe adicional). O MT5 Bridge da SQX pode ter limitações com ordens limit (usar market/stop como alternativa).
- **Quando não usar:** Se o mercado está em range de H4 prolongado (ADX H4 < 20), considerar suspender temporariamente ou usar estratégia de mean reversion sem filtro direcional.

### 6. Exemplo Prático Conceptual

**Estratégia: XAUUSD H1+H4 Trend Following com Entrada em Pullback**

- **Filtro de tendência (H4):** Close > EMA(50) no H4 (tendência de alta) e EMA(50) > EMA(100) no H4 (tendência acelerada). Só entrar long.
- **Sinal de entrada (H1):** Preço toca a EMA(20) no H1 vindo de cima (pullback), e RSI(14) no H1 está entre 40 e 55 (não sobrevendido extremo, não overbought).
- **Ordem de entrada:** Stop order 10 pips acima do máximo da última barra H1.
- **Stop Loss:** 1.5 × ATR(14) no H1 abaixo da entrada.
- **Take Profit:** 2.5 × ATR(14) no H1 acima da entrada.
- **Trailing stop:** Após atingir 1× ATR de lucro, ativar trailing de 1.5 × ATR.
- **Exit adicional:** Sair se Close H4 cruza abaixo de EMA(50) H4 (tendência reverteu no higher TF).

*Resultado esperado: 4–8 trades/mês, PF 1.4–2.0, Max DD < 15%, com posições a durar 2–5 dias.*

---

## Tabela-Resumo Comparativa

| Timeframe / Combo | Mercados ideais | Estilo dominante | Trades/mês esperados | Tempo de geração (relativo) | Risco de overfit | Adequado para prop firms? | Recomendação final |
|---|---|---|---|---|---|---|---|
| **M15** | EURUSD, GBPUSD, XAUUSD, NAS100 | Mean reversion, breakout sessão | 15–40 | Rápido | Alto | Com muito cuidado | Usar só com filtros rigorosos e portfólios de várias estratégias; requer reoptimização frequente |
| **M30** | EURUSD, GBPUSD, XAUUSD, SP500 | Breakout, momentum, mean reversion | 8–20 | Médio | Médio-Alto | Sim, com cuidado | Bom equilíbrio frequência/qualidade; ponto de partida ideal para iniciantes em SQX |
| **H1** | Todos os majors, XAUUSD, índices | Trend following, pullback, breakout | 4–12 | Médio | Médio | Sim | Timeframe padrão recomendado; melhor equilíbrio robustez/frequência; benchmark da comunidade |
| **H4** | Todos os majors, XAUUSD, pares exóticos | Trend following swing, breakout estrutural | 2–6 | Lento (dados escassos) | Baixo-Médio | Não recomendado (prazo FTMO) | Excelente para contas funded sem prazo; combinar com H1 para prop firms |
| **M15 + M30** | EURUSD, GBPUSD, XAUUSD | Mean reversion com filtro de tendência | 6–15 | Médio (2× M15 simples) | Médio | Sim | Reduz falsos sinais M15; adequado se M15 simples já tem > 300 trades; backtesting mais lento |
| **H1 + H4** | Todos os majors, XAUUSD, índices | Trend following com contexto swing | 3–8 | Lento | Baixo-Médio | Sim (marginal) | Combinação mais robusta; menor degradação OOS; ideal para portfólios de longo prazo |

---

## Notas Metodológicas Gerais

### Robustez cross-timeframe como teste de validação

Uma prática padrão na comunidade SQX é testar qualquer estratégia gerada no seu timeframe nativo nos timeframes adjacentes:

- Estratégia M15 → testar em M30 e H1 (PF > 1.0 exigido)
- Estratégia H1 → testar em M30 e H4 (PF > 1.0 exigido)
- Estratégia H4 → testar em H1 e D1 (PF > 1.0 exigido)

Se a estratégia "colapsa" no timeframe adjacente, o edge é provavelmente um artefacto daquele timeframe específico.

> Fonte: nononsensetrader.com — "Building a Custom EURUSD H1 Project" (testa M30, H4, cross-pair)

### Spread e slippage: valores de referência

| Instrumento | Spread de geração recomendado | Slippage |
|---|---|---|
| EURUSD | 2 pips | 1 pip |
| GBPUSD | 3 pips | 1–2 pips |
| USDJPY | 2 pips | 1 pip |
| XAUUSD | 30–40 pips | 5–10 pips |
| NAS100 | 2–3 pontos | 1–2 pontos |
| SP500 (SPX500) | 0.5–1 ponto | 0.3–0.5 pontos |

*Usar sempre valores acima do spread real do broker para simular alargamento em eventos de volatilidade.*

### Sequência de trabalho recomendada por timeframe

```
1. Escolher timeframe e instrumento
2. Definir dados IS + OOS (verificar comprimento)
3. Configurar building blocks (simplicidade primeiro)
4. Gerar com filtros básicos (PF>1.3, trades>min)
5. Pré-selecionar top 50-100 estratégias
6. Correr Walk-Forward Matrix nas selecionadas
7. Correr Monte Carlo (slippage +50%, trade shuffle)
8. Testar robustez cross-timeframe
9. Testar robustez cross-pair (instrumentos correlacionados)
10. Selecionar 3-5 estratégias não correlacionadas para portfólio
```

### Quando usar cada timeframe (regra prática)

- **Conta prop firm com prazo de 30 dias:** M30 ou H1 como base; adicionar M15 no portfólio
- **Conta funded sem prazo:** H1 + H4 como base; mais tranquilo para o trader
- **PC lento / pouco tempo de geração:** H4 ou D1; menos barras = geração mais rápida
- **PC rápido / maximizar diversificação:** M15 + M30 + H1 em paralelo
- **Iniciante em SQX:** Começar sempre pelo H1; é o melhor equilíbrio para aprender o processo

---

## Fontes Consultadas

- [No Nonsense Trader — Building a Custom EURUSD H1 Project in StrategyQuant X](https://nononsensetrader.com/building-a-custom-eurusd-h1-project-in-strategyquant-x-step-by-step-logic-explained/)
- [No Nonsense Trader — Strategy Quant Building Block Settings](https://nononsensetrader.com/strategy-quant-building-block-settings/)
- [No Nonsense Trader — Chapter 4: Architecting Your Edge](https://nononsensetrader.com/chapter-4-architecting-your-edge-building-initial-strategies/)
- [StrategyQuant — How to Build Multi-Time Frame Strategies (H1 + D1 Filter)](https://strategyquant.com/blog/how-to-build-multi-time-frame-strategies-h1-d1-filter/)
- [StrategyQuant — Master Multi-Chart & Time Frame Strategies](https://strategyquant.com/blog/master-multi-chart-time-frame-strategies-in-strategyquant/)
- [StrategyQuant — Building mean-reversion strategies using templates and limit orders](https://strategyquant.com/blog/building-mean-reversion-strategies-using-templates-and-limit-orders/)
- [StrategyQuant — Walk-Forward Matrix (doc)](https://strategyquant.com/doc/strategyquant/walk-forward-matrix/)
- [StrategyQuant — Walk-Forward Optimization (doc)](https://strategyquant.com/doc/strategyquant/walk-forward-optimization/)
- [StrategyQuant — Forum: Minimum number of trades - different timeframes](https://strategyquant.com/forum/topic/minimum-number-of-trades-different-timeframes/)
- [StrategyQuant — Forum: H1, H4, D](https://strategyquant.com/forum/topic/6275-h1-h4-d/)
- [StrategyQuant — Forum: Optimal settings for strategy generation](https://strategyquant.com/forum/topic/3088-optimal-settings-for-strategy-generation-exist-its-not-personal-preference/)
- [StrategyQuant — Forum: Recommended Initial Data period for Building](https://strategyquant.com/forum/topic/recommended-workflow/)
- [StrategyQuant — Forum: Spreads and Slippage For Different CFDs](https://strategyquant.com/forum/topic/spreads-and-slippage-for-different-cfds-and-testing-for-robustness/)
- [StrategyQuant — Forum: Seeking Advice for Prop Firm Challenge](https://strategyquant.com/forum/topic/seeking-advice-developing-a-strategy-for-prop-firm-challenge-exams/)
- [StatOasis — StrategyQuant X Review](https://statoasis.com/post/strategyquant-x-review-the-no-code-way-to-build-trading-strategies)
- [HobbieCode — StrategyQuant: la mejor herramienta para generar sistemas](https://www.hobbiecode.com/strategyquant-la-mejor-herramienta-para-generar-sistemas-de-trading/)
- [Quantified Models — StrategyQuant X](https://www.quantifiedmodels.com/algorithmic-trading-products/trading-builders/strategyquant-x/)
- [Joel's Algo Journal — How I Build Strategies in StrategyQuant X](https://joelsalgojournal.substack.com/p/how-i-build-strategies-in-strategyquant)
- [StrategyQuant — Forum: Handling Overfitting in StrategyQuant-Generated Strategies](https://strategyquant.com/forum/topic/handling-overfitting-in-strategyquant-generated-strategies/)
- [StrategyQuant — Forum: Finding Robust and High-performing strategies](https://strategyquant.com/forum/topic/4729-finding-robust-and-high-performing-strategies/)

---

*Itens marcados com **(verificar)** não foram confirmados em fontes primárias durante esta pesquisa e devem ser testados no próprio SQX ou verificados no fórum oficial antes de serem adoptados como referência.*

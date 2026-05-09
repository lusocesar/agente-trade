# Open Secrets do Algo Trading — O Que a Comunidade Sabe Mas Não Publica

> **Propósito deste ficheiro:** Compilar o conhecimento prático que circula em fóruns fechados, comentários enterrados no Reddit, episódios de podcasts entre profissionais, e conversas privadas — mas que raramente aparece em cursos pagos ou artigos mainstream. A linha ética é clara: apenas práticas legais, legítimas e que qualquer trader pode usar. Nada de manipulação de mercado, insider trading, ou exploits técnicos contra brokers.
>
> **Tom:** Factual. Sem sensacionalismo. O equivalente ao que um mentor a 500€/h diria entre cervejas.

---

## Índice

1. [Edges de Execução que Ninguém Publica](#1-edges-de-execução-que-ninguém-publica)
2. [Edges de Prop Firms que Não se Discutem Alto](#2-edges-de-prop-firms-que-não-se-discutem-alto)
3. [Edges de Mercado Pouco Publicados](#3-edges-de-mercado-pouco-publicados)
4. [Edges em SQX que os Pros Não Partilham](#4-edges-em-sqx-que-os-pros-não-partilham)
5. [Realidades Duras que o Marketing Esconde](#5-realidades-duras-que-o-marketing-esconde)
6. [Setup Técnico que Dá Vantagem Real](#6-setup-técnico-que-dá-vantagem-real)
7. [Aspetos Psicológicos e Operacionais que Ninguém Ensina](#7-aspetos-psicológicos-e-operacionais-que-ninguém-ensina)
8. [Realidades sobre Publicações e Gurus](#8-realidades-sobre-publicações-e-gurus)

---

## 1. Edges de Execução que Ninguém Publica

### 1.1 Slippage Assimétrico entre Brokers

**O que é:** Em plataformas STP/ECN verdadeiras, o slippage pode ser positivo (execução a melhor preço do que pedido) ou negativo. O que a comunidade sabe e os brokers raramente publicam é que o comportamento do slippage varia significativamente conforme:

- O modelo de execução (A-book vs. B-book vs. híbrido)
- A hora do dia
- A sessão de mercado
- O volume da ordem

**O que os pros sabem:** Brokers com execução STP/ECN real (onde ordens passam para liquidity providers) podem dar slippage positivo em condições de alta liquidez — por exemplo, durante overlaps de Londres/Nova Iorque em EURUSD. Em condições de baixa liquidez (sessão asiática, feriados), o slippage negativo torna-se mais frequente e mais largo.

**Por que não se publica:** Os brokers B-book têm conflito de interesses direto em revelar como gerem o slippage. Os A-book genuínos têm incentivo em dizer que o slippage é "aleatório e simétrico", mesmo quando os dados mostram assimetrias sistemáticas em certas condições. A comunidade no Reddit r/algotrading discute isto em threads, mas não há study formal público porque qualquer publicação alerta os brokers para ajustarem os seus sistemas.

**Implicação prática:** Testar um EA num broker B-book e depois corrê-lo num A-book genuíno dá resultados diferentes — mesmo com as mesmas condições de mercado. **(verificar)** Alguns traders reportam diferenças de 0.5–1.5 pips médios por trade entre brokers aparentemente "iguais" no mesmo par.

> Fontes: [Finxsol — A-Book vs B-Book](https://finxsol.com/blog/a-book-vs-b-book-brokers-understanding-forex-broker-models-and-profitability/), [Finance Magnates — Slippage e execução](https://www.financemagnates.com/forex/bloggers/understanding-slippage-consequences-unfair-execution/), [YourFintech — Hybrid models](https://yourfintech.com/blog/a-book-vs-b-book-vs-hybrid-models-technical-implementation-guide/)

---

### 1.2 A-Book vs. B-Book vs. Híbrido — O Que Realmente Importa Para EAs

**O modelo de negócio que a comunidade conhece:**

| Modelo | Lógica | Implicação para EAs |
|--------|--------|---------------------|
| **A-Book (STP/ECN)** | Broker passa ordens para LP externo, ganha na comissão | Lucros do trader não prejudicam o broker. Confortável para EAs rentáveis. |
| **B-Book (Market Maker)** | Broker toma o lado oposto das ordens, ganha quando o cliente perde | Broker tem incentivo direto em que o EA falhe. Spreads podem alargar em momentos chave. |
| **Híbrido** | Clientes rentáveis vão para A-book; clientes perdedores ficam em B-book | Routing dinâmico: o broker segmenta clientes por profitabilidade. |

**O que ninguém diz explicitamente:** A maioria dos brokers retail opera híbrido. Quando um EA começa a ser consistentemente rentável, o broker pode reroute-ar as ordens do cliente para A-book (onde os custos de execução são maiores) sem notificação. Isto é legal. O trader nota uma deterioração gradual no slippage/spread que atribui a "condições de mercado".

**O que dizem os dados:** Testes de execução independentes em 2024 mostraram que brokers A-book médios executam em <30ms; brokers B-book (dealing desk) em ~90ms. Para EAs que não são HFT, esta diferença tem impacto limitado — o impacto real vem dos spreads e do modelo de pricing.

**Por que não se discute alto:** Os brokers não têm obrigação de publicar os seus critérios de routing. E os traders que descobrem que foram movidos para A-book têm dificuldade em provar a causa.

> Fonte: [YourPropFirm — Brokerage Models](https://yourpropfirm.com/understanding-brokerage-models/)

---

### 1.3 Latency Gaps e Vantagem de Co-localização

**O que a comunidade sabe mas raramente articula:** A proximidade física entre o VPS onde corre o EA e o servidor de trading do broker importa — mas não da forma que a maioria pensa.

Para EAs standard (swing, day trading, trends) com entradas em H1/H4/D1, a latência raramente é o fator limitante. Para scalpers e EAs que reagem a news ou que entram em abertura de sessão, a diferença entre 1ms e 75ms pode representar 1.70 pip por 120 trades — ou seja, $170 de custo adicional por lote.

**Localizações que importam:**

| Broker/Servidor | Melhor VPS Cidade |
|----------------|-------------------|
| IC Markets, Pepperstone, Tickmill | Equinix LD4, Londres |
| FTMO, prop firms europeias | Frankfurt (DE4), Amesterdão (AM3) |
| Brokers US-based | NY4/NY5, New Jersey |
| Brokers asiáticos | Singapura (SG1), Tóquio (TY3) |

**O que não se publica:** O MQL5 VPS oficial serve bem para continuidade mas não é o mais rápido. VPS comerciais como New York City Servers, QuantVPS, ou servidores Equinix colocalizados com o broker específico dão latências single-digit ms vs. 20–50ms do MQL5 VPS.

**Por que não se discute:** Discutir isto abertamente ajuda a perceber que a vantagem de latência é estrutural e não replicável por todos. Os providers de VPS premium têm interesse em manter o assunto técnico e opaco.

> Fontes: [VPS Forex Trader — Algorithmic trading guide](https://www.vpsforextrader.com/blog/algorithmic-trading-guide/), [QuantVPS — Best VPS for algo trading](https://www.quantvps.com/blog/best-vps-algorithmic-trading), [NYCS — Latency trading](https://newyorkcityservers.com/)

---

### 1.4 GMT Offset Arbitrage — O Edge Que Está no Calendário

**O problema:** A abertura/fecho da vela diária (D1) não é universal. Diferentes brokers usam servidores GMT+0, GMT+2 ou GMT+3. Isto cria velas diárias literalmente diferentes para o mesmo instrumento no mesmo dia.

**O edge prático:** Estratégias que usam velas diárias (breakouts, ATR, close-to-open gaps) têm performance diferente dependendo do GMT do broker. O padrão "New York Close" (GMT+2 no inverno, GMT+3 no verão) é considerado o mais próximo do "dia real" de trading institucional — a sessão fecha com o fecho de Nova Iorque às 17:00 ET.

**O que os pros fazem:** Quando desenvolvem em SQX ou fazem backtests manuais, verificam sempre se o broker usa NY close. Pepperstone, IC Markets, e a maioria dos brokers australianos usam este standard. Brokers com GMT+0 produzem velas diárias artificialmente "partidas" no meio da sessão americana.

**Impacto real:** Uma estratégia de breakout de vela diária que parece robusta num broker GMT+2 pode mostrar performance significativamente diferente num broker GMT+0 — mesmo com o mesmo histórico de mercado, porque os OHLC de cada vela são calculados em momentos diferentes.

**Por que não se publica:** A maioria dos tutoriais de backtesting ignora este ponto completamente. Só quem teve uma estratégia "correr diferente" no live vs. backtest acaba por investigar a causa.

> Fontes: [ProfitF — Broker server time](https://www.profitf.com/articles/forex-education/forex-broker-server-time-gmt-offset/), [ForexDarkSide — GMT offsets](https://forexdarkside.com/forex-lesson-6-part-2), [InvestingGoal — Brokers por GMT](https://investingoal.com/forex/broker/gmt/)

---

### 1.5 Rebates de Comissão via Introducing Brokers

**O que existe mas ninguém anuncia:** Grandes Introducing Brokers (IBs) negociam rebates de comissão com os brokers que representam. Este rebate — tipicamente $1–5 por lote standard em forex — é partilhado parcialmente com traders de alto volume, mas não é publicado em nenhuma lista de preços oficial.

**Como funciona na prática:**
1. Trader com volume alto (>50 lotes/mês) contacta um IB conhecido na comunidade (há listas em fóruns privados no Discord/Telegram)
2. IB confirma rebate por lote baseado em volume projetado
3. Rebate é pago mensalmente, fora da plataforma do broker

**Montante típico:** **(verificar)** Em EURUSD com IC Markets (comissão base $3.5/lote/lado), um IB pode devolver $1.00–1.50/lote. Para um trader que faz 100 lotes/mês, são $100–150/mês de redução de custos efetiva — equivalente a 0.28–0.43 pip por trade.

**Por que não se publica:** Os brokers não querem que seja público porque cria pressão para generalizar os descontos. Os IBs têm interesse em manter a informação em circulação fechada porque é a base do seu negócio.

> Fontes: [FXLeaders — Rebates](https://www.fxleaders.com/forex-brokers/cashback-forex-rebates/), [Myfxbook Rebates](https://www.myfxbook.com/reviews/rebate-programs/17,1), [FBS — IB Commission](https://fbs.com/fbs-academy/traders-blog/forex-ib-commission)

---

### 1.6 Liquidity Providers por Trás dos Brokers

**O que a maioria dos traders não sabe:** Os brokers STP/ECN não acedem diretamente ao "mercado interbancário". Acedem a um ou mais Liquidity Providers (LPs) — entidades como LMAX, Currenex, Hotspot, XTX Markets, Jump Trading, ou banks tier-1. A qualidade do LP determina os spreads, a profundidade de mercado, e o comportamento em momentos de baixa liquidez.

**Implicação prática:**
- Brokers com acesso a múltiplos LPs (5+) têm spreads mais competitivos em condições normais
- Durante sessões mortas (Tokyo mid-session, sexta à tarde em verão), brokers com poucos LPs podem ter spreads 3–5x maiores que o normal
- EAs que têm regras de spread máximo devem calibrar esses limites por sessão, não usar um valor fixo

**Como descobrir quais LPs um broker usa:** Alguns brokers publicam esta informação (Pepperstone, IC Markets, Tickmill listam os seus LPs). Para os que não publicam, a qualidade do L2 depth of market disponível na plataforma é um proxy razoável.

**Por que não se discute:** A cadeia broker → LP → ECN é opaca por design. Os LPs não querem visibilidade pública porque negoceiam pricing bilateralmente com cada broker.

---

## 2. Edges de Prop Firms que Não se Discutem Alto

### 2.1 A Realidade do Modelo de Negócio das Prop Firms

**O que o marketing não diz diretamente:** A grande maioria das prop firms retail não são prop firms no sentido clássico (capital próprio em risco). São essencialmente simuladores de trading com fundo de prémios alimentado pelas taxas de challenge.

**O modelo de negócio real:**

```
Receita: taxas de challenge × volume de participantes
Custos:  payouts aos traders que passam + custos operacionais

Lucro = taxa_média × n_participantes - payout_rate × funded_accounts × profit_médio
```

**Dados da comunidade (via análise de 300.000+ contas em 10 firms):**
- Taxa de passagem de challenge: ~14%
- Taxa de payout (de todos os que tentam): ~7%
- Payout médio: ~4% do valor da conta funded
- ROI médio para quem chega ao payout: ~4x o custo do challenge

**O dado mais revelador:** A FTMO reportou €329M de receita em 2024 com €62.5M de lucro líquido — uma margem de ~19%. Para uma empresa que "apoia traders", isto revela que a maioria do dinheiro vem de traders que falham os challenges ou perdem a conta funded antes do primeiro payout.

**Por que não se publica:** As prop firms têm incentivo óbvio em apresentar-se como parceiros dos traders. Discutir o modelo de negócio abertamente reduz o volume de challenges vendidos. **(verificar)** Estimativas da comunidade apontam para que >70% da receita de uma prop firm venha de traders que nunca chegam a um payout.

> Fontes: [QuantVPS — Prop Firm Statistics](https://www.quantvps.com/blog/prop-firm-statistics), [FunderPro — Pass Rates 2025](https://funderpro.com/blog/prop-trading-pass-rates-in-2025-what-the-data-really-shows/), [Finance Magnates — 1 in 20 pass](https://www.financemagnates.com/forex/only-1-in-20-traders-pass-prop-firm-challenges-reports-the-funded-trader/), [CoinLaw — FTMO Statistics](https://coinlaw.io/ftmo-statistics/)

---

### 2.2 A "Challenge Stack" e o ROI Real

**O que a comunidade de algo traders descobriu:** Comprar múltiplos challenges da mesma strategy é matematicamente equivalente a diversificar risco de drawdown. Se uma estratégia tem 40% de probabilidade de passar um challenge, comprar 3 challenges aumenta a probabilidade de pelo menos uma passagem para ~78%.

**Cálculo simplificado:**
```
P(pelo menos 1 passa) = 1 - (1 - 0.40)^3 = 1 - 0.216 = 78.4%
Custo: 3 × taxa do challenge
ROI esperado: payout_esperado × 78.4% - custo_total_challenges
```

**Quando faz sentido:** Para EAs com win rate de challenge >35% e custo de challenge baixo (<$200), o "stacking" melhora o ROI esperado. Para challenges caros com baixa probabilidade de passagem, aumenta o custo total sem benefício proporcional.

**O que a comunidade sabe mas raramente escreve:** Alguns traders compram challenges em waves — primeiro 2–3, e depois mais se os primeiros passarem — para gerir capital de challenges. Esta prática é completamente legal e não viola os termos de nenhuma prop firm conhecida.

**Por que não se discute alto:** As prop firms claramente não têm interesse em promover este pensamento. E traders individuais que descobriram este framework têm interesse em manter a vantagem privada.

> Fonte: [PropFirmApp — Multiple Accounts](https://propfirmapp.com/learn/multiple-prop-firm-accounts), [Photon Trading — Multiple firms](https://www.photontradingfx.com/blog/can-you-trade-for-multiple-prop-firms)

---

### 2.3 Arbitragem entre Prop Firms

**O que os traders sistemáticos fazem:** Correr a mesma estratégia em múltiplas prop firms simultaneamente (FTMO + E8 + The5ers, por exemplo) com contas funded.

**Vantagem real:**
- Diversificação de risco de drawdown entre contas independentes
- Múltiplos fluxos de payout do mesmo edge
- Hedging de risco operacional (uma firm fecha, outras continuam)

**Quando NÃO funciona:**
- Se a estratégia opera pares ilíquidos onde o volume combinado de múltiplas contas afeta a execução
- Se as firms têm regras anti-hedging que proíbem posições opostas (atenção: algumas firms interpretam "hedging" de forma ampla)
- Se não há capacidade operacional para monitorizar 10+ contas simultaneamente

**Limite prático:** A comunidade identifica 3–5 contas como sweet spot. Acima de 5, o overhead operacional aumenta mais depressa que o retorno marginal, e o risco de erro de gestão cresce.

**Por que não se discute:** Traders com esta setup funcionando têm incentivo zero em publicar — publicar atrai escrutínio das próprias firms sobre práticas de conta múltipla.

> Fonte: [Newyorkcityservers — Managing Multiple Accounts](https://newyorkcityservers.com/blog/managing-multiple-prop-firm-accounts), [BrightFunded — Scaling](https://brightfunded.com/blog/scaling-your-trading-business-leveraging-multiple-prop-firm-accounts)

---

### 2.4 Gestão Não-Óbvia da Consistency Rule

**O que é a consistency rule:** Maioria das prop firms com esta regra estabelece que nenhum dia pode representar >25–50% do lucro total do período. Objetivo declarado: evitar traders que "apostam tudo" num dia de notícias.

**O que a comunidade descobriu sobre gestão legal:**
1. **Nivelamento de sizing:** Reduzir tamanho de posição após dias muito lucrativos para "diluir" o peso percentual desse dia no total
2. **Timing de payout:** Pedir payout apenas quando a distribuição de lucros diários está suficientemente equilibrada
3. **Filtros de notícias:** Desligar o EA em datas de high-impact news não para proteger o drawdown, mas para evitar um único dia dominante que depois crie restrição de consistency

**O que nunca está escrito nos termos:** Algumas firms aplicam a consistency rule retroativamente ao calcular a elegibilidade de payout — não apenas ao longo do challenge. Traders que passaram o challenge e entraram em conta funded continuam sujeitos à rule durante cada período de payout. **(verificar)**

**Por que não se discute alto:** Discutir estratégias de gestão de regras cria a perceção de "gaming the system", mesmo quando tudo é completamente legal. Os traders que dominam isto preferem não alertar as firms para os padrões.

> Fontes: [PropFirmApp — Consistency Rule](https://propfirmapp.com/learn/consistency-rule), [Consistency Rule Calculator](https://consistencyrulecalculator.org/), [AtlasFunded — No Consistency Rule](https://www.atlasfunded.com/post/prop-firms-with-no-consistency-rules)

---

### 2.5 Por Que Algumas Firms "Preferem" Traders Perdedores

**A realidade estrutural:** Firms que operam como pure-play challenge revenue (sem capital real no mercado) ganham mais com traders que:
1. Pagam challenge
2. Falham ou perdem a conta funded rapidamente
3. Compram novo challenge (repeat buyers)

**Dado revelador:** A análise de 300.000+ contas mostrou que apenas 0.072% dos participantes chegam ao primeiro payout. Isto significa que 99.928% do dinheiro entra e não sai como payout.

**O que a comunidade suspeita mas é difícil de provar:** Algumas firms podem ter regras de drawdown deliberadamente calibradas para maximizar falhas em condições normais de mercado (e não apenas em condições extremas). A "Daily Drawdown" de 5% parece razoável até se perceber que algumas estratégias têm drawdowns intradia de 3–4% que são normais e saudáveis a longo prazo.

**Sinal de uma firm com modelo sustentável (paga de verdade):** Historial verificável de payouts (ver PayoutJunction.com), testemunhos com provas de transferência bancária, regulação FCA/ASIC/CySEC, e transparência sobre número de traders funded ativos.

**Por que não se discute:** Acusar diretamente uma prop firm de design predatório é litigioso. A comunidade fala em "selective enforcement" em Discord privados mas raramente em público.

> Fontes: [EarnForex — Getting Paid](https://www.earnforex.com/guides/getting-paid-by-prop-firms-isnt-easy/), [Payout Junction](https://payoutjunction.com/), [PropFirmMatch Payouts](https://propfirmmatch.com/payouts)

---

## 3. Edges de Mercado Pouco Publicados

### 3.1 Sessões "Esquecidas" com Ineficiências

**Tokyo/Sydney overlap (00:00–02:00 GMT):**
- AUD/JPY e NZD/JPY têm os seus melhores padrões de range aqui
- Liquidez suficiente para EAs mas menor competição algorítmica que em Londres
- Mean reversion tende a funcionar melhor neste período que breakout **(verificar)**

**Por que não se publica:** As sessões overlap de Londres/Nova Iorque são o foco de 90% do conteúdo de trading. A sessão asiática tem má reputação de "não fazer nada" — o que cria oportunidade para quem a conhece bem.

**Tokyo mid-session (03:00–06:00 GMT):**
- JPY pairs têm movimentos previsíveis relacionados com flows do Bank of Japan e exportadores japoneses a cobrir exposição
- USD/JPY e EUR/JPY mostram padrões de reversão após runs asiáticos **(verificar)**

---

### 3.2 Pares "Esquecidos" com Edges Mais Simples

**A lógica:** Pares muito líquidos (EURUSD, GBPUSD, USDJPY) são cobertos por algoritmos institucionais em milissegundos. Qualquer edge simples é arbitrado quase instantaneamente. Pares menos líquidos têm menos competição algorítmica e preservam edges mais simples por mais tempo.

**Pares onde a comunidade reporta edges mais duráveis:**

| Par | Característica | Tipo de edge mais comum |
|-----|---------------|------------------------|
| USD/PLN | Semi-ilíquido, correlacionado com EUR/USD mas com lag | Momentum de médio prazo |
| USD/ZAR | Alta volatilidade, driven por commodities e EM flows | Trend following com filtro de regime |
| EUR/TRY | Driven por política do banco central turco | Mean reversion com filtro de notícias |
| AUD/NZD | Par correlacionado com diferencial de taxas de juro | Carry trade com regime filter |
| CAD/CHF | Raramente coberto, correlacionado com oil e risk-off | Breakout de longo prazo |

**Caveat importante:** Pares exóticos têm spreads mais largos. Um edge em USD/ZAR que parece robusto no backtest pode ser destruído pelos spreads reais — especialmente fora das horas de boa liquidez. Sempre calibrar com spreads variáveis e dados de tick reais.

**Por que não se publica:** Publicar edges em pares específicos acelera o alpha decay. A comunidade privada (Discord/Telegram de traders sérios) troca esta informação mas raramente em fóruns públicos.

---

### 3.3 Padrões de Final de Período

**Rebalancing de fim de mês:** Gestores de fundos com mandato de manter alocações fixas (ex.: 60/40 equity/bond) precisam de rebalancear no último dia útil do mês. Isto cria fluxos previsíveis em FX (compra ou venda de USD em função da performance das equities no mês).

**O que a comunidade usa:** Para EAs em índices (S&P500, Nasdaq via CFD) e em USD/JPY ou USD/CHF, os últimos 2–3 dias úteis do mês têm padrões de momentum ligeiramente superiores ao baseline. **(verificar)**

**Triple Witching (3ª sexta de março, junho, setembro, dezembro):** Expiração simultânea de stock options, stock index options, e stock index futures nos EUA. As últimas 2 horas de trading têm:
- Volume muito acima da média
- Movimentos de rebalancing institucionais que criam "spikes" no final da sessão
- Para índices CFD (NAS100, SPX500), o comportamento da última hora desta sexta é distinto do padrão normal

**Pré-feriado nos EUA:** Volumes reduzem 30–60% nos dias antes de feriados americanos major (Thanksgiving, 4 de julho, etc.). EAs de scalping e mean reversion têm performance deteriorada; trend following pode ter resultados distorcidos. A comunidade sabe que desligar EAs nestes dias é frequentemente a decisão correcta — mas poucos backtests incorporam este filtro explicitamente.

> Fontes: [CBOE — SPX Expirations](https://www.cboe.com/tradable_products/sp_500/spx_end_of_month_options/specifications), [QuantifiedStrategies — OPEX effect](https://www.quantifiedstrategies.com/the-option-expiration-week-effect/), [Option Alpha — Triple Witching](https://optionalpha.com/learn/triple-witching)

---

### 3.4 Roll-Over de Futuros e Impacto em CFDs de Índices

**O problema que poucos backtests tratam correctamente:** Contratos de futuros (ES para S&P, NQ para Nasdaq, CL para crude oil) têm datas de expiração. Quando o contrato front-month expira e o contrato próximo passa a ser o ativo de referência, existe um "gap" de preço que não é um movimento de mercado real — é apenas a diferença entre os dois contratos (determinada pelo custo de carry, dividendos esperados, etc.).

**Impacto nos CFDs de índices:** CFDs como NAS100 ou SPX500 oferecidos por brokers retail são normalmente baseados no contrato de futuros front-month. No momento do roll (tipicamente 1–2 semanas antes da expiração), o preço do CFD pode "saltar" artificialmente alguns pontos.

**O edge:** EAs que medem breakouts, ATR, ou que usam níveis de suporte/resistência podem ser enganados por estes gaps artificiais. Os pros filtram as datas de roll dos calendários de futuros (disponíveis no CME Group) e excluem esse período ou ajustam os parâmetros.

**O que os dados mostram:** Para crude oil (CL), o roll tem impacto especialmente pronunciado em CFDs de energia. Para índices, o impacto varia por broker — alguns ajustam automaticamente, outros não.

> Fontes: [Quantitative Brokers — The Roll](https://www.quantitativebrokers.com/theroll), [Medium — Rolling Futures Contracts for Algo Trading](https://medium.com/algorithmic-and-quantitative-trading/rolling-futures-contracts-how-to-create-a-continuous-chart-for-algo-trading-d2f9d968ae68), [CME Group — Weekly & EOM Options FAQ](https://www.cmegroup.com/trading/equity-index/weekly-eom-options-faq.html)

---

### 3.5 Gap Trading: Quando Funciona e Quando Não

**Estatísticas que a comunidade usa:**
- Forex weekend gaps: >70% fecham nos primeiros 2 dias de sessão
- Morning gaps em equities com volume decrescente ao longo do dia: ~80% de probabilidade de fill até ao fecho
- Continuation gaps (com volume alto e momentum claro): tendem a não ser fechados rapidamente

**A regra não escrita:** Gap fill em forex funciona melhor quando o gap é causado por "indigestão de fim de semana" (posições fechadas por precaução na sexta, reabertas na segunda) e não por news fundamental real. Quando o gap está alinhado com um evento macro significativo (ex.: eleição, resultado de FOMC), a probabilidade de fill cai drasticamente.

**Para EAs:** Estratégias de gap fade no Sunday open (abertura de domingo 22:00 GMT) têm funcionado historicamente em EURUSD e GBPUSD com stop generoso e target de retorno ao nível de fecho da sexta. A comunidade no r/algotrading discute variantes disto, mas raramente com dados quantitativos publicados.

> Fontes: [Capital.com — Gap Trading](https://capital.com/en-int/learn/trading-strategies/gap-trading), [EBC Financial — Gap Trading](https://www.ebc.com/forex/what-is-gap-trading-and-how-to-profit-from-price-gaps)

---

### 3.6 Primeira e Última Hora — Dois Regimes Distintos

**O que os dados mostram para equities/índices:**

**Primeira hora (09:30–10:30 ET):**
- Maior volatilidade do dia na maioria das sessões
- Reação a overnight news e earnings
- Opening Range Breakout (ORB): a range dos primeiros 15–30 minutos define muitas vezes o high ou low do dia
- Breakout desta range com volume acima da média tem edge documentado em S&P e Nasdaq

**Última hora (15:00–16:00 ET, "Power Hour"):**
- Volume sobe para segundo pico diário
- Institucional fecha posições do dia
- Rebalancing de ETFs indexados ao fecho
- Tendências formadas durante o dia tendem a ser amplificadas, não revertidas

**O que raramente se ensina:** Estas duas janelas têm regimes opostos em termos de estratégia. Na primeira hora, breakout funciona melhor; na última hora, momentum/trend continuation tem edge. EAs com horário fixo que ignoram esta distinção estão a perder uma camada de contextualização importante.

**Para forex:** O equivalente mais próximo é o primeiro e último 30 minutos da sessão de Londres (08:00–08:30 GMT) e o overlap Londres/Nova Iorque (13:00–15:00 GMT). **(verificar)**

> Fontes: [QuantifiedStrategies — Last Hour Trading](https://www.quantifiedstrategies.com/the-return-during-the-last-hour-trading/), [TradingSim — First Hour Trading](https://www.tradingsim.com/blog/first-hour-trading), [Robot Wealth — Time assumptions](https://robotwealth.com/what-assumptions-are-you-making-about-time-in-your-trading/)

---

## 4. Edges em SQX que os Pros Não Partilham

### 4.1 Workflow de "Killer Detection" — Descartar 99% Depressa

**O que os principiantes fazem:** Geram 1000 estratégias, analisam cada uma individualmente, ficam presos em análise infinita.

**O que os pros fazem:** Implementam um funil de filtros em cascata para eliminar 99% das estratégias automaticamente antes de qualquer análise manual.

**Filtros de primeiro nível (configurar no Builder antes de gerar):**
1. **Mínimo de trades por mês:** A maioria dos pros usa 2–3 trades/mês mínimo. Estratégias com menos de 200 trades em 10 anos têm significância estatística insuficiente
2. **Profit Factor mínimo:** 1.3 é um floor razoável no in-sample. Abaixo disto, descarta-se
3. **Ratio Net Profit / Max Drawdown:** >3.0 como requisito mínimo absoluto
4. **Win/Loss Ratio ajustado por expectância:** Não basta win rate alto — verificar que a expectância por trade é positiva

**Filtros de segundo nível (aplicar no Databank):**
1. **OOS performance > IS performance em termos de drawdown:** Se o OOS tem drawdown proporcionalmente maior, é sinal de overfit
2. **Monte Carlo com 10% de trades removidos aleatoriamente:** A estratégia deve sobreviver (manter profit factor >1.0) em >80% das simulações
3. **Parameter permutation test:** Mudar cada parâmetro ±10% não deve causar colapso de performance

**O segredo que ninguém publica como checklist:** A maioria dos bons traders em SQX tem um documento de "kill criteria" — uma lista de red flags que automaticamente elimina uma estratégia sem análise adicional. Criar este documento antes de começar a gerar estratégias (não depois) é o que separa o workflow profissional do amador.

> Fontes: [StrategyQuant — Types of robustness tests](https://strategyquant.com/doc/strategyquant/types-of-robustness-tests-in-sqx/), [Joel's Algo Journal — How I Build Strategies in SQX](https://joelsalgojournal.substack.com/p/how-i-build-strategies-in-strategyquant), [StatOasis — SQX Review](https://statoasis.com/post/strategyquant-x-review-the-no-code-way-to-build-trading-strategies)

---

### 4.2 Fitness Functions Customizadas

**O problema com as fitness functions default:** As métricas padrão do SQX (net profit, profit factor básico) seleccionam estratégias que maximizaram retorno no histórico — o que é exatamente a definição de overfit.

**Fitness functions que a comunidade usa para reduzir overfit:**

**Pessimistic Profit Factor (PPF):**
```
PPF = (net profit × (1 - desvio_padrão_retornos)) / (max_drawdown × (1 + desvio_padrão_retornos))
```
Penaliza estratégias com alta variabilidade nos retornos, mesmo que o profit factor bruto seja bom. Mais conservador e mais robusto.

**Sharpe Ratio penalizado por skew:**
Um Sharpe ratio alto com skew negativa (muitos pequenos ganhos e perdas raras mas devastadoras) é um sinal de martingale ou sistema frágil. A fitness function deve incluir penalização por skew negativa.

**Ratio IS/OOS degradation:**
Seleccionar estratégias onde a performance OOS não degrada mais de X% vs. IS. Uma degradação de 30–40% é aceitável; degradação >60% sugere overfit severo.

**Quando ignorar Walk-Forward Analysis:**
- Estratégias com poucos trades (< 50 por período WF): o WF não tem dados suficientes para ser estatisticamente significativo
- Estratégias puramente baseadas em price action simples (ex.: simple breakout + time filter): o WF pode criar artefactos de over-optimization do próprio processo WF
- Contexto de validação final: se a estratégia já passou Monte Carlo robusto e permutation test, o WF pode ser redundante

**Por que não se partilha:** Estas configurações representam centenas de horas de experiência. São a diferença entre gerar lixo e gerar estratégias com edge real. A comunidade SQX tem fórum oficial onde parte desta informação circula, mas os settings específicos de pros activos raramente aparecem publicamente.

> Fontes: [StrategyQuant Forum — Overfitting](https://strategyquant.com/forum/topic/handling-overfitting-in-strategyquant-generated-strategies/), [StrategyQuant — Walk-Forward Matrix](https://strategyquant.com/doc/strategyquant/walk-forward-matrix/), [BuildAlpha — Robustness Testing](https://www.buildalpha.com/robustness-testing-guide/)

---

### 4.3 Custom Snippets que Dão Edge Real

**Sem publicar código, o que os tipos de blocos fazem diferença:**

**Regime Filters:**
Blocos que detectam o "estado" do mercado antes de abrir posição:
- ATR relativo ao ATR médio dos últimos N dias (volatilidade acima/abaixo da média)
- Direcção da EMA de longo prazo (só long acima da EMA200, só short abaixo)
- Filtro de "dead market" baseado em range das últimas X sessões
Estes filtros reduzem drasticamente trades em condições de mercado onde a estratégia não funciona bem — o que melhora tanto o profit factor como a robustez OOS.

**Volatility-Aware Exits:**
Em vez de stop loss fixo em pips, usar ATR × multiplicador:
- Em períodos de baixa volatilidade, stop mais apertado
- Em períodos de alta volatilidade, stop mais largo
- Reduz stops desnecessários em mercados que "respiram" mas não reverteram o trend

**Time-of-Day Momentum Blocks:**
Filtrar entradas apenas nas janelas de sessão onde a estratégia tem edge documentado. Parece simples mas a maioria dos EAs gerados no SQX sem estes filtros corre 24h e dilui a performance com trades em horas mortas.

**Trailing Stop baseado em estrutura de mercado:**
Em vez de trailing stop em pips fixos, trailing em função dos últimos N swing highs/lows. Mais natural e menos susceptível a "stop fishing" por parte de market makers.

**Por que não se partilha código:** Os snippets mais poderosos são vantagem competitiva directa. Publicar o código torna-os disponíveis para os competidores — e em estratégias com edges pequenas (que é a norma em algo trading retail), cada competidor adicional reduz o edge.

> Fonte: [StrategyQuant Features](https://strategyquant.com/features/), [StrategyQuant Forum — IS/OOS Ranking](https://strategyquant.com/forum/topic/what-rules-do-you-use-for-your-is-and-oos-ranking/)

---

### 4.4 Estratégias "Boring" que Funcionam — O Segredo da Simplicidade

**O paradoxo do algo trading:** As estratégias mais robustas são muitas vezes as mais simples. Uma estratégia de breakout de sessão com filtro de hora do dia e exit no fim da sessão pode ser mais durável em live que uma estratégia com 15 indicadores customizados.

**Por que a simplicidade é mais robusta:**
- Menos parâmetros = menos graus de liberdade para overfit
- Mais intuitiva para interpretar quando se deteriora
- Mais fácil de diagnosticar se o edge ainda existe
- Menos provável de ser "quebrada" por mudanças menores no broker/dados

**Estratégias que a comunidade não menciona por serem "não-sexy":**
1. Opening Range Breakout com filtro de hora: entrar no breakout da range da primeira hora de Londres, exit no fecho da sessão de Londres
2. Daily close momentum: se o fecho D1 está acima da média de 10 dias, long no open de amanhã com exit no fecho (simples trend filter)
3. Weekend gap fade em EURUSD: fade do gap de domingo com stop generoso e target no fecho da sexta

**Por que não se publica:** Estratégias simples são percepcionadas como "amadorismo" em comunidades de algo trading onde todos querem mostrar sistemas complexos. Há também o efeito "se publico, diluo o edge".

> Fonte: [Robot Wealth — Easy vs Hard Games](https://robotwealth.com/easy-games-vs-hard-games-in-trading/)

---

### 4.5 Configurações Avançadas do SQX que a Maioria Ignora

**Multi-Symbol Cross-Validation:**
Testar se uma estratégia funciona em múltiplos instrumentos correlacionados antes de a declarar robusta no instrumento alvo. Ex.: uma estratégia de EURUSD deve ter alguma lógica que também funcione em GBPUSD ou AUDUSD (com parâmetros diferentes). Se funciona apenas em EURUSD e em mais nenhum par com estrutura semelhante, é suspeito.

**Walk-Forward Matrix (WFM) em vez de Walk-Forward simples:**
O WFM testa múltiplas combinações de janelas IS/OOS e mostra visualmente se existe uma região estável de robustez ou se a performance é altamente dependente da janela exacta escolhida. Se a estratégia só sobrevive numa combinação específica de IS/OOS, é overfit ao próprio processo de WF.

**Minimum Trades Filter (o valor "correcto" que ninguém discute):**
Em 10 anos de dados com 2 trades/mês = ~240 trades. Isto dá significância estatística razoável mas não excelente. Pros com requisitos mais exigentes pedem 3–4 trades/mês = 360–480 trades. Abaixo de 200 trades no backtest completo, qualquer resultado é estatisticamente fraco.

**Geração com timeframes múltiplos e o "paradoxo da resolução":**
Gerar em M15 e depois testar em H1 e H4 como cross-validation. Se a lógica da estratégia é robusta, deve ter alguma versão funcional em múltiplos timeframes. Se funciona apenas em M15 e colapsa em todos os outros, provavelmente é noise.

> Fontes: [StrategyQuant — Ranking Options](https://strategyquant.com/doc/strategyquant/ranking-options/), [StrategyQuant Academy](https://sq.academy/), [Unger Academy — Walk Forward](https://ungeracademy.com/posts/how-to-use-walk-forward-analysis-you-may-be-doing-it-wrong)

---

## 5. Realidades Duras que o Marketing Esconde

### 5.1 Taxa Real de Sucesso

**Cursos de algo trading:**
Não existe estudo independente publicado. A estimativa da comunidade (baseada em posts de Reddit, ForexFactory, e Discord privados) é que <5% dos compradores de cursos de algo trading geram lucro sustentado em live trading depois de 12 meses. **(verificar)**

**EAs do MQL5 Market:**
- Em 2024, o MQL5 Market tinha >10.000 EAs listados
- A maioria dos EAs com track record publicado mostra performance crescente no início, seguida de deterioração
- A comunidade estima que <10% dos EAs com 6+ meses de live track record mostram performance positiva consistente após esse período **(verificar)**
- O viés de sobrevivência é brutal: EAs que colapsum são removidos ou deixam de ter updates; os que ainda aparecem nos resultados de pesquisa tendem a ser os que tiveram início de vida mais favorável

**O problema do Myfxbook como prova:**
A plataforma pode ser manipulada. Contas "live" podem ser na realidade demo. Resultados verificados pelo Myfxbook não validam que o mesmo EA vai funcionar na conta do comprador (diferenças de broker, spread, execução, conta real vs. demo). Posts no ForexFactory e Reddit documentam casos específicos de manipulação.

> Fontes: [Medium — Truth About Automated Forex Strategies](https://turmanaube.medium.com/the-truth-about-automated-forex-strategies-alpha-decay-and-the-hunt-for-the-edge-d7782f4a3acd), [ForexFactory — Myfxbook manipulation thread](https://www.forexfactory.com/thread/588456-be-cautious-of-myfxbook-stats-they-can-be-manipulated.), [Reddit r/algotrading — EA success rates, verificar threads específicos]

---

### 5.2 O Ciclo de Vida de uma Estratégia

**O que a comunidade sabe mas raramente é dito de forma directa:**

```
Fase 1 — Descoberta (2–4 semanas)
Backtest parece excelente. Entusiasmo máximo.
Risco: 99% das estratégias descobertas nunca chegam a live.

Fase 2 — Validação (4–8 semanas)
OOS testing, Monte Carlo, paper trading.
Risco: Maioria das estratégias falham aqui (ou deveria).

Fase 3 — Live testing com tamanho mínimo (2–6 meses)
Performance diverge do backtest por razões variadas.
Risco: Tentar "consertar" a estratégia em live é o erro mais comum.

Fase 4 — Live estabilização ou morte (6–18 meses)
Se sobreviveu, pode ser escalada com maior confiança.
A maioria das estratégias de curto prazo não chega à Fase 4.

Fase 5 — Deterioração gradual (variável)
Edge diminui. Drawdowns aumentam.
Momento de retirar: quando a curva de equity em live diverge do modelo por >2 desvios padrão.
```

**Tempos de vida típicos por tipo de estratégia:**
- HFT (sub-segundo): dias a semanas
- Intraday scalping: 3–6 meses
- Intraday swing (M15–H1): 6–18 meses
- Day trading (H4–D1): 1–3 anos
- Macro/position (D1–W1): 3–10 anos

**Por que não se publica:** A informação de que estratégias morrem é inconveniente para vendedores de EAs. Para traders sérios, publicar o tempo de vida das suas estratégias revela o alpha — que outros explorariam.

> Fonte: [Medium — Alpha Decay and Automated Strategies](https://turmanaube.medium.com/the-truth-about-automated-forex-strategies-alpha-decay-and-the-hunt-for-the-edge-d7782f4a3acd)

---

### 5.3 Drawdowns Reais vs. Publicados

**A distinção que ninguém explica nos cursos:**

| Tipo de Drawdown | O que mede | Relevância |
|-----------------|------------|------------|
| **Max Drawdown (backtest)** | Pior queda pico-a-vale no histórico | Otimista — o pior histórico não é o pior possível |
| **Max Drawdown (live)** | Pior queda pico-a-vale em conta real | Realista — mas ainda só o passado |
| **Expected Worst Drawdown** | Estimativa estatística do pior drawdown num horizonte de X anos | O que os pros monitorizam |

**A regra prática que a comunidade usa:** Multiplicar o max drawdown do backtest por 2–3x para estimar o drawdown real que eventualmente vai acontecer. Um sistema com 10% de max drawdown no backtest provavelmente vai ter um drawdown de 20–30% em algum momento da sua vida live.

**Por que os vendedores não usam esta métrica:** Porque "espere um drawdown de 25–30%" não vende tão bem como "max drawdown histórico de 10%".

**O problema do drawdown em contas funded:** Numa conta de $100K com regra de drawdown de 10%, o trader tem apenas $10K de buffer. Se o "drawdown real esperado" da estratégia é 25K, a estratégia vai inevitavelmente quebrar o limite — independentemente de ter edge a longo prazo.

---

### 5.4 A Regra dos 6 Meses e o Alpha Decay

**O que a comunidade observa:** A maioria dos EAs que mostram 6+ meses de live track record positivo já estão em fase de deterioração ou próximos dela. O motivo: os primeiros 6 meses de um EA são muitas vezes os melhores porque:
1. O trader lançou-o num período favorável ao tipo de estratégia
2. A estratégia ainda não foi "descoberta" por outros
3. As condições de mercado que geraram o edge no backtest ainda estão presentes

**O que fazer com esta informação:** Quando avaliar um EA para compra ou cópia, procurar:
- Track record de pelo menos 12 meses (não 6)
- Performance relativamente uniforme ao longo do track record (não apenas no início)
- Drawdown live consistente com o backtest

**Por que não se publica:** Vendedores de EAs lançam os seus produtos quando o backtest é mais favorável. É estruturalmente impossível lançar um EA "no pior momento" — por isso os primeiros meses são sistematicamente os melhores.

> Fonte: [Robot Wealth — Trading Without Edge](https://robotwealth.com/trading-without-edge-thats-expensive-gambling-i-said/)

---

### 5.5 Por Que Vendedores Sérios Não Publicam Myfxbook

**A razão que ninguém diz directamente:**
1. **Alpha decay acelerado:** Publicar um sistema em funcionamento convida outros a replicá-lo ou a "front-run" o mesmo edge. Em mercados competitivos, mais utilizadores do mesmo edge = edge menor para todos.
2. **Pressão de suporte insustentável:** Um EA com Myfxbook público gera clientes de todo o mundo com perguntas de suporte 24/7. Para um trader individual, o custo de suporte de 100 clientes que "não percebem o que está a acontecer" é insuportável.
3. **Responsabilidade percebida:** Publicar resultados cria expectativas que quando não são atingidas geram conflito.

**A posição dos pros genuínos:** Comercializar EAs ou métodos apenas para uma audiência pequena e qualificada, sem track record público. Isso significa que os melhores EAs nunca aparecem no MQL5 Market — o que explica porque o MQL5 Market está maioritariamente repleto de produtos mediocres.

> Fonte: [Myfxbook Community — Track Record](https://www.myfxbook.com/community/general/track-record/8917,1)

---

## 6. Setup Técnico que Dá Vantagem Real

### 6.1 Co-location Acessível ao Retail

**O que existe e poucas pessoas usam bem:**

**Tier 1 (Melhor para scalpers/news traders):**
- VPS diretamente no datacenter do broker (ex.: Equinix LD4 para IC Markets/Pepperstone)
- Latência: 0.1–1ms para o servidor de trading
- Custo: $50–200/mês
- Providers: New York City Servers, QuantVPS, BeeksFX, Forex VPS

**Tier 2 (Adequado para a maioria dos EAs):**
- VPS na mesma cidade/região do broker
- Latência: 1–10ms
- Custo: $20–80/mês
- Providers: Vultr, DigitalOcean com localização manual, Contabo

**Tier 3 (Suficiente para swing/position):**
- VPS em qualquer localização com boa ligação à internet
- Latência: 20–100ms
- Custo: $5–20/mês

**Como verificar a latência do seu VPS para o servidor do broker:** Usar ping ou traceroute para o IP do servidor de trading MT5 (visible em Tools > Options > Server na plataforma). Latência <5ms é adequado para a maioria dos EAs.

**Por que não se discute:** Providers de VPS premium têm interesse em manter o assunto técnico. A comunidade de scalpers conhece isto bem mas não escreve guias públicos para não aumentar a concorrência.

> Fontes: [VPS Forex Trader — Network Latency](https://tradingfxvps.com/network-latency-deep-dive-2025-understanding-routing-cross-connect-in-forex-vps/), [QuantVPS — VPS Forex](https://www.quantvps.com/blog/vps-forex), [MassiveGRID — VPS for Trading Bots](https://massivegrid.com/blog/vps-for-forex-trading-bots-low-latency/)

---

### 6.2 Multi-Account Orchestration

**O que os pros fazem (legal):**
1. Correr o EA numa conta "master" (pode ser uma conta própria demo ou live com tamanho mínimo)
2. Usar um trade copier local (MT4Copier, Duplikium, MetaCopier) para copiar para contas "slave" (contas funded em múltiplas prop firms)
3. Toda a operação está num único VPS com um IP fixo — crítico para prop firms que monitorizam comportamento de IP

**Configuração correcta:**
- O copier deve estar instalado no mesmo VPS que as instâncias MT5 das contas funded
- Nunca usar copiers cloud que mudam de IP (Duplikium cloud, etc.) para prop firms — é um red flag nos sistemas de detecção
- Ratio de lotes deve ser ajustado por conta para respeitar os limites de risco individuais

**Limites legais conhecidos:**
- Copiar entre as suas próprias contas: totalmente legal
- Nunca fazer hedge entre contas na mesma firm: viola as regras de quase todas as firms
- Não usar timestamps de entrada idênticos em 5+ contas na mesma firm simultaneamente: pode activar sistemas de detecção automatizados

> Fontes: [MT4Copier — Multi-Account Management](https://www.mt4copier.com/what-is-trade-sharing-multi-account-forex-management/), [MT4Copier — Prop Trading Best Practices](https://www.mt4copier.com/prop-trading-best-practices-multi-account-copying/)

---

### 6.3 Tick Data Limpo — A Diferença que Poucos Testam

**O problema com o tick data default do MT5:**
O MT5 descarga dados de tick do servidor do broker actual. Isto significa:
- A qualidade dos dados varia por broker
- Alguns brokers "throttle" os ticks (não registam cada update de preço)
- Dados históricos podem ter gaps ou artefactos de períodos antes do broker existir

**O que os pros usam:**
- **Tickstory** (gratuito/pago): fonte de tick data histórica independente, dados de Dukascopy
- **Birt's Tick Data Suite** (para MT4): gold standard histórico para backtesting em MT4, inclui spreads variáveis históricos
- **Dukascopy JForex data**: dados institucionais, mas requer conhecimento de importação
- **True Tick na MT5 nativa**: MT5 tem capacidade de backtesting com "Every tick based on real ticks" que é melhor que MT4 mas ainda depende da qualidade dos dados do broker

**Impacto real:** Para EAs que usam ordens de mercado com slippage, a diferença entre spreads fixos (como a maioria dos backtests default usa) e spreads variáveis reais pode ser de 20–40% no profit factor. Uma estratégia que parece excelente com spreads fixos pode ser borderline com spreads variáveis históricos.

**Por que não se discute amplamente:** A maioria dos vendedores de EAs usa spreads fixos nos backtests porque os resultados parecem melhores. Publicar backtests com spreads variáveis é mais honesto mas menos apelativo.

> Fontes: [Birt's EA Review — Tick Data Suite](https://eareview.net/tick-data-suite), [MQL5 Blog — Tick Data Quality](https://www.mql5.com/en/blogs/post/762517), [Tickstory — Import to MT5](https://tickstory.com/how-to-import-tick-data-into-metatrader-5-for-back-testing/)

---

### 6.4 Hardware para SQX — O Que Faz Diferença Real

**CPU:** O SQX é CPU-bound durante a geração de estratégias. Multi-core com alta clock speed é o factor mais importante. A comunidade reporta que um Ryzen 9 7950X (16 cores) gera 3–5x mais estratégias por hora que um i7 de geração anterior. Mais cores = mais estratégias por hora = mais oportunidades de encontrar edge real.

**RAM:** SQX com projetos grandes pode usar 32–64GB de RAM. 16GB é o mínimo; 32GB é o recomendado para projetos sérios. NVMe SSD para o diretório de dados do SQX (leitura de tick data em backtests é intensiva em I/O).

**GPU:** Não relevante para SQX standard. O SQX não usa GPU para computação.

**Cloud vs. Local:** A comunidade divide-se. Cloud (AWS, Azure) permite escalar CPU temporariamente para runs intensivos e depois desligar. Local tem latência de disco menor e não tem custo recorrente. Para runs de 24–48h, cloud pode ser mais económico. Para uso diário, hardware local dedicado é preferido.

**Por que não se publica:** É informação mundana que ninguém quer escrever um tutorial sobre ela — mas a diferença de performance entre hardware médio e bom pode ser 4–10x no tempo de geração.

---

### 6.5 Backups e Disaster Recovery — O Que os Pros Têm

**O que acontece (e que ninguém fala até acontecer):**
- VPS cai no meio de um trade
- Windows update reinicia o servidor à meia-noite e fecha o MT5
- Provider de VPS tem outage
- Ficheiro de config do EA corrompe

**Setup mínimo que a comunidade de pros usa:**
1. **VPS primário:** Corre todos os EAs, monitorização activa
2. **VPS secundário (standby):** MT5 instalado e configurado mas EAs em pausa, pronto para activar em 5 minutos
3. **Alertas de monitorização:** MT5 Reporter, alertas de Telegram via EA, ou serviços como FX Blue Live para notificação se a conexão cair
4. **Backups automáticos diários:** Pasta de dados do MT5 (incluindo ficheiros .set dos EAs) para cloud storage (Google Drive, Dropbox)

**Por que ninguém ensina isto em cursos:** Não é "exciting". Mas um EA que corre sozinho sem supervisão e sem redundância é um risco operacional real que pode causar mais danos que uma estratégia marginalmente pior mas bem monitorizada.

---

## 7. Aspetos Psicológicos e Operacionais que Ninguém Ensina

### 7.1 Quando Puxar o Plug — Sinais que a Estratégia Morreu

**O erro mais comum:** Esperar que as estatísticas confirmem oficialmente que a estratégia morreu. Nessa altura, já se perdeu 50–100% do drawdown máximo tolerável.

**Sinais precoces que a comunidade usa:**

1. **Distribuição de trades muda:** Se a estratégia sempre teve 45% win rate e agora mostra 30% nos últimos 30 trades, é sinal de alarme. A amostra pode ser pequena, mas vale investigar.

2. **Slippage aumentou sistematicamente:** O slippage médio por trade piorou sem razão óbvia (mudança de broker, horário, etc.). Pode indicar que o edge dependia de condições de execução que mudaram.

3. **Correlação com market regime:** Se o regime de mercado mudou (ex.: de trending para ranging) e a estratégia foi desenvolvida em trending, o underperformance é esperado e potencialmente temporário. Se o regime é favorável mas a estratégia continua a underperformar, o edge pode ter desaparecido.

4. **2 desvios padrão de underperformance:** Definir à priori o critério: se o retorno mensal cair abaixo de (média - 2×desvio padrão) durante 3 meses consecutivos, a estratégia é colocada em revisão. Este critério previne decisões emocionais.

**Por que não se ensina:** Os cursos de trading ensinam a "ter paciência com o sistema". Isso é correcto em certas circunstâncias, mas torna-se desastroso quando o sistema genuinamente morreu. A distinção entre "drawdown normal" e "início de deterioração permanente" é a competência mais difícil de ensinar — e a mais valiosa.

---

### 7.2 A "Depressão Pós-Passing" — O Fenómeno que Ninguém Menciona

**O que acontece:** Muitos traders que passam o challenge da prop firm com sucesso (às vezes após múltiplas tentativas) entram num estado de ansiedade ou paralisia quando recebem a conta funded.

**Porque acontece:**
- O challenge é um "jogo" com regras claras e um objetivo definido. A conta funded é diferente: o objetivo é gerir risco a longo prazo, não "ganhar o jogo"
- A presença de capital "real" (mesmo que seja o capital da firm) activa diferentes respostas emocionais
- O trader que foi agressivo o suficiente para passar o challenge pode não ter as competências emocionais para ser conservador o suficiente para manter a conta funded

**Dados:** Survey do PipFarm (abril 2025): 40% dos prop traders reportaram desafios de saúde mental; apenas 11.2% classificaram-se como "muito bem-sucedidos". O padrão de "blow the funded account quickly after passing" é suficientemente comum para ter nome na comunidade.

**O que faz diferença:** Tratar a conta funded exactamente como se trataria uma conta pessoal real de tamanho equivalente — mesmo sizing rules, mesmo risk management, sem tentar "acelerar" porque "não é dinheiro meu".

> Fonte: [ForTraders — What to Expect After Funded](https://www.fortraders.com/blog/what-to-expect-after-getting-funded-by-a-prop-firm)

---

### 7.3 O Custo Psicológico de Correr 20 EAs Simultaneamente

**O que a comunidade raramente discute:** Mais EAs simultâneos não é sempre melhor. A correlação entre sistemas, a atenção disponível para monitorizar problemas, e o custo cognitivo de perceber por que uma carteira de 20 EAs está a underperformar são custos reais.

**Problemas práticos:**
- Se 15 dos 20 EAs têm correlação alta com o mesmo par ou com o mesmo regime de mercado, a diversificação é ilusória — na realidade têm concentração de risco
- Quando algo corre mal (e vai correr), é muito mais difícil diagnosticar num portfolio de 20 EAs do que num de 3–5
- O overhead de gestão (verificar que todos estão a correr, updates de dados, ajustes de parâmetros) escala com o número de EAs

**O que os pros fazem:** Manter um portfolio de 5–8 EAs genuinamente não-correlacionados é mais eficiente que 20 EAs com sobreposição. A selecção de EAs pelo critério de correlação de returns (não apenas de instrumentos) é a competência que diferencia a gestão de portfolio séria.

---

### 7.4 Por Que Vendedores Sérios Não Querem Clientes Iniciantes

**A economia do suporte:**
- Um cliente experiente (trader de 3+ anos, entende MT5, sabe o que é drawdown) gera poucas perguntas de suporte, entende que os resultados variam, e permanece cliente por mais tempo
- Um cliente iniciante gera 10–20x mais suporte, sai quando vê o primeiro drawdown significativo, e às vezes pede reembolso

**Implicação para avaliação de vendedores:**
- Vendedores que filtram os seus clientes (ex.: fazem call de qualificação, pedem histórico de trading) são muitas vezes mais sérios do que os que vendem a toda a gente
- Um vendedor que diz explicitamente "este produto não é para iniciantes absolutos" está provavelmente a dizer a verdade — ao contrário do que parece, esta posição é mais honesta

**Por que não se discute:** Dizer que "não quero clientes iniciantes" parece elitismo ou arrogância. Na realidade é uma posição de negócio racional baseada na economia de suporte.

---

## 8. Realidades sobre Publicações e Gurus

### 8.1 Como Detectar Backtest Fitting em Cursos e EAs

**Red flags concretos e mensuráveis:**

| Red Flag | O que sugere |
|----------|-------------|
| Sharpe Ratio > 3.0 no backtest | Overfit muito provável. Em trading real, Sharpe > 2.0 é excelente. |
| Profit Factor > 2.5 sem spreads variáveis | Spreads fixos nos backtests inflacionam artificialmente PF |
| Max Drawdown < 5% com retorno anual > 30% | Matematicamente suspeito. Ou spreads fixos, ou Cherry-picking de período |
| Equity curve sem flat periods | Nenhuma estratégia real tem lucro todos os meses. Se a curva sobe constantemente, está optimizada |
| Apenas um instrumento, um timeframe | Sem cross-validation entre instrumentos ou timeframes relacionados |
| Sem OOS testing documentado | O resultado apresentado foi optimizado no mesmo período que serve de "prova" |
| Backtest apenas de 2019–2024 | Evita o crash de 2008, o flash crash de 2015, o COVID spike de 2020 |
| Parâmetros "exactos" sem sensitivity analysis | Se o sistema precisa exactamente de SL=47.3 pips para funcionar, está overfitted |

**O teste simples:** Perguntar ao vendedor: "Qual é o resultado OOS num período que não foi usado no desenvolvimento?" Se não souber responder ou ficar defensivo, é má sinal.

> Fontes: [LuxAlgo — Backtesting Traps](https://www.luxalgo.com/blog/backtesting-traps-common-errors-to-avoid/), [Medium — Stop Faking Results](https://medium.com/algorithmic-and-quantitative-trading/stop-faking-your-results-the-most-common-backtesting-pitfalls-to-avoid-f8dd94d1ca8e), [BuildAlpha — Robustness Testing](https://www.buildalpha.com/robustness-testing-guide/)

---

### 8.2 Quem Realmente Trade vs. Quem Só Vende Cursos

**Sinais de alguém que genuinamente trade:**
1. Tem conta live auditada (não Myfxbook self-reported) com terceiro independente (ex.: FX Blue, BarTrack)
2. Fala de drawdowns específicos e como os geriu — não apenas de winning trades
3. Consegue explicar **por que** a estratégia funciona em termos de market mechanics (não apenas "backtestou bem")
4. Actualiza publicamente com honestidade quando estratégias falham ou periodos são difíceis
5. O seu negócio principal não depende exclusivamente de venda de cursos — tem outra fonte de rendimento de trading

**Sinais de alguém que principalmente vende:**
1. Screenshots de lucros mas sem auditoria verificável
2. Constantemente a lançar "novos produtos" que resolvem os problemas dos anteriores
3. Testimonials sem contexto (quanto capital? qual o drawdown? quanto tempo correram?)
4. Evita perguntas técnicas específicas sobre o funcionamento interno das estratégias
5. O website tem mais marketing que conteúdo técnico

---

### 8.3 Por Que Certos Quants Saíram de Hedge Funds Para Vender Cursos

**As razões legítimas:**
1. **Capital máximo explorado:** Estratégias que funcionam até $10M de AUM são inúteis para um fund de $1B. O único mercado para elas é o retail.
2. **Burn-out institucional:** A cultura de hedge funds é exigente. Alguns quants saem genuinamente para lifestyle, e vender conhecimento é mais sustentável que trading de alta intensidade.
3. **Estratégias temporalmente limitadas:** Um quant que descobriu um edge em 2015 e que sabe que está a acabar pode monetizá-lo através de cursos antes que expire completamente.

**As razões menos nobres:**
1. A estratégia não funciona bem o suficiente para atrair capital institutional mas parece impressionante a retail investors
2. O rendimento de cursos é mais previsível que o trading — especialmente em períodos de drawdown

**Como distinguir:** Verificar se o curso/livro explica a lógica de market mechanics de forma que permite ao aluno adaptar e criar as suas próprias estratégias, ou se apenas ensina a replicar uma estratégia específica. O primeiro tipo tem valor real independentemente de quando a estratégia original morreu.

**Exemplos de quants com credibilidade documentada:** Ernest Chan (livros "Algorithmic Trading", "Quantitative Trading"), Euan Sinclair (opções), Jim Simons (Renaissance — nunca vendeu cursos, aliás). O padrão de credibilidade real inclui publicação académica, historial verificável, e transparência sobre limitações.

---

### 8.4 A Verdadeira Razão Pela Qual Prop Firms São Populares

**Além do marketing:** As prop firms tornaram-se populares porque resolvem um problema real — acesso a capital — mas a maioria não são o que parecem.

**O que são realmente:**
1. As que são maioritariamente simuladores (capital virtual, funded accounts não são dinheiro real no mercado) — a maioria do mercado
2. As que têm algum capital real comprometido (minoria, tipicamente as mais antigas e com auditorias externas)

**Por que continuam populares apesar da taxa de falha de ~93%:**
1. O custo de entrada (challenge fee) é pequeno em relação ao capital prometido
2. O "sonho" de gerir $100K com $200 de investimento é irresistível
3. A narrativa de "prop trader" tem status na comunidade que o trader retail normal não tem
4. Para traders com edge real, prop firms são genuinamente a melhor forma de aceder a capital sem AUM mínimo

**A verdade que a comunidade avançada sabe:** Prop firms fazem sentido para traders com estratégias verificadamente rentáveis que precisam de escalar. Para traders sem edge confirmado em live, são principalmente uma forma cara de aprender que o trading é difícil.

> Fonte: [CoinLaw — FTMO Statistics](https://coinlaw.io/ftmo-statistics/), [QuantVPS — Prop Firm Statistics](https://www.quantvps.com/blog/prop-firm-statistics)

---

## Apêndice: Recursos para Aprofundar

### Podcasts e Blogs com Conteúdo de Alta Densidade

| Recurso | Foco | Nota |
|---------|------|------|
| [Better System Trader](https://bettersystemtrader.com/) | Systematic trading, entrevistas com pros | Alta qualidade, foco prático |
| [Robot Wealth Blog](https://robotwealth.com/blog/) | Edge real, market mechanics honestos | Kris Longmore é um dos mais honestos do espaço |
| [StatOasis](https://statoasis.com/) | SQX e backtesting | Foco italiano, muita profundidade técnica |
| [Quantified Strategies](https://www.quantifiedstrategies.com/) | Estatísticas de padrões de mercado | Dados verificáveis |
| [QuantStart](https://www.quantstart.com/) | Educação quant self-study | Bom para quem quer aprender a programar strategies |
| [r/algotrading](https://www.reddit.com/r/algotrading/) | Comunidade, discussão aberta | Filtrar ruído; os posts com mais upvotes e comentários enterrados têm mais valor |
| [ForexFactory — Sistemas automáticos](https://www.forexfactory.com/forum/22-trading-systems) | Comunidade + track records públicos | Threads antigas com 100+ páginas têm ouro enterrado |
| [Payout Junction](https://payoutjunction.com/) | Tracking de payouts de prop firms | Fonte mais honesta de dados sobre quem paga realmente |

### Livros Essenciais (sem marketing)

- Ernest Chan, *Algorithmic Trading: Winning Strategies and Their Rationale* (Wiley, 2013) — ainda a referência mais prática
- Ernest Chan, *Quantitative Trading* (Wiley, 2021, 2ª ed.) — atualizado com exemplos em Python
- Euan Sinclair, *Volatility Trading* (Wiley) — para quem quer perceber edge em opções
- David Aronson, *Evidence-Based Technical Analysis* (Wiley) — fundamentals de como testar sem data snooping

---

*Última atualização do research: Maio 2026. Marcar como (verificar) os pontos baseados em wisdom de comunidade sem fonte primária — validar com experiência própria antes de aplicar.*

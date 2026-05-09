# Engenharia Reversa das Regras de Prop Firms — Funding Mode para EApacksMT5

> Documento de referência operacional para configuração de EAs em "Funding Mode".
> Versão: Maio 2026. Verificar regras oficiais antes de cada challenge — firmas alteram
> condições com frequência.

---

## Índice

1. [FTMO](#1-ftmo)
2. [The5ers](#2-the5ers)
3. [E8 Markets](#3-e8-markets)
4. [FundedNext](#4-fundednext)
5. [FundingPips](#5-fundingpips)
6. [Tier 2 — Cobertura Leve](#6-tier-2--cobertura-leve)
7. [Tabelas Comparativas](#7-tabelas-comparativas)
8. [Setfile Universal "Funding Mode"](#8-setfile-universal-funding-mode)

---

## 1. FTMO

**Site oficial regras:** https://ftmo.com/en/trading-objectives/
**Forbidden practices:** https://ftmo.com/en/forbidden-trading-practices/
**FAQ notícias:** https://ftmo.com/en/faq/can-i-trade-news/

### 1.1 Modelos de Challenge e Contas

| Modelo | Fases | Limite de tempo | Profit target |
|--------|-------|-----------------|---------------|
| 2-Step Challenge | 2 fases + funded | Ilimitado | 10% (P1) + 5% (P2) |
| 1-Step Challenge | 1 fase + funded | Ilimitado | 10% |
| Swing (variante) | 2 fases + funded | Ilimitado | 10% + 5% (sem restrições news) |

**Preços 2-Step (referência Abril 2026):**

| Conta | Taxa challenge | Daily loss limit | Max loss | Profit target |
|-------|---------------|-----------------|----------|---------------|
| $10 000 | €89 | $500 | $1 000 | $1 000 |
| $25 000 | €250 | $1 250 | $2 500 | $2 500 |
| $50 000 | €345 | $2 500 | $5 000 | $5 000 |
| $100 000 | €540 | $5 000 | $10 000 | $10 000 |
| $200 000 | €1 080 | $10 000 | $20 000 | $20 000 |

**Preços 1-Step:**

| Conta | Taxa challenge |
|-------|---------------|
| $10 000 | €79 |
| $200 000 | €999 |

Todas as taxas de challenge são **reembolsadas no primeiro payout** após passar.

### 1.2 Regras de Drawdown

#### Daily Drawdown (Perda Diária Máxima)

- **2-Step:** 5% do saldo inicial da conta
- **1-Step:** 3% do saldo inicial da conta (mais restritivo)
- **Cálculo:** Baseado em **equity**, não apenas balance — inclui posições abertas em floating loss, comissões e swaps
- **Fórmula:** `Equity atual < (Balance na meia-noite anterior − 5% do capital inicial)`
- **Reset:** Meia-noite CET/CEST (hora de Berlim/Praga). Usar Timezone Converter no site FTMO para converter para horário local
- **Intraday:** Monitorizado continuamente ao longo do dia — qualquer equity abaixo do limite em qualquer momento = violação imediata
- **Armadilha crítica:** Se uma posição aberta tem floating loss que, somada ao resultado do dia, ultrapassa o limite e passa por meia-noite — viola o limite do *novo* dia imediatamente

**Exemplo ($100 000, 2-Step):**
- Saldo no início do dia: $102 000
- Limite diário: $102 000 − $5 000 = **$97 000 de equity**
- Se equity cair abaixo de $97 000 em qualquer momento do dia → violação

#### Maximum Drawdown (Perda Máxima Total)

- **Valor:** 10% do capital inicial (fixo para todos os modelos)
- **Tipo:** **Estático** — o floor nunca se move para cima com os lucros
- **Exemplo ($100 000):** Floor = $90 000. Mesmo que a conta cresça para $130 000, o floor mantém-se em $90 000

#### Consistency Rule / Best Day Rule

- **2-Step:** Sem consistency rule formal
- **1-Step:** Best Day Rule — o melhor dia não pode representar mais de **50%** dos lucros acumulados dos dias positivos
  - Não é violação automática — é uma condição que impede completar o challenge até o rácio melhorar
  - Continuar a operar até o best day ser ≤50% do total positivo
- **Mínimo de dias de trading (2-Step):** 4 dias (dias com pelo menos 1 posição aberta, na janela 00:00-23:59 CET)
- **1-Step / Funded:** Sem mínimo de dias

### 1.3 Regras sobre EAs e Estratégias

| Prática | Permitido? |
|---------|-----------|
| Expert Advisors (EAs) | Sim, sem pré-aprovação |
| Copy trading (conta própria) | Não — cópias entre contas do mesmo trader são proibidas |
| HFT / latency arbitrage | **Proibido** |
| Tick scalping | **Proibido** |
| Scalping normal (posições de segundos/minutos) | Permitido |
| News trading (Challenge/Verification) | Permitido sem restrições |
| News trading (funded account standard) | Restrito — janela de **2 minutos antes e depois** de eventos major |
| News trading (funded account Swing) | Permitido sem restrições |
| Weekend holding | Permitido |
| Martingale / Grid | **Proibido** (considerado "hyperactivity" e manipulação) |
| Hedging (mesma conta) | Permitido com limitações |
| Hedging (entre contas para contornar Best Day) | **Proibido** |
| Máx. requests/dia | 2 000 (inclui modificações de SL/TP, não só ordens abertas) |
| Máx. ordens simultâneas | ~200 |

**Eventos restritos no funded account (janela ±2 min):**

- USD: Fed Funds Rate, NFP, CPI, FOMC Minutes → afeta pares USD e Gold (XAUUSD), US Indices, DXY
- EUR: Main Refinancing Rate → pares EUR
- GBP: Official Bank Rate, CPI → pares GBP
- CAD/AUD/NZD: Rate decisions, employment data, CPI
- CHF: SNB Policy Rate
- Oil: Crude Oil Inventories

> **Nota importante:** SL/TP que disparam durante a janela ±2 min também contam como violação no funded account. Mover SL fora da janela antes dos eventos.

**"Gap trading" proibido:** Não abrir posições nas 2 horas antes de um mercado fechar por 2+ horas.

### 1.4 Modelo de Payout

| Parâmetro | Valor |
|-----------|-------|
| Profit split inicial | 80% |
| Profit split máximo | 90% (via Scaling Plan) |
| Primeiro payout | 14 dias após o primeiro trade no funded |
| Frequência | A cada 14 dias (bi-semanal) |
| Scaling Plan | +25% de capital + 90% split após condições cumpridas |
| Reembolso da taxa | Com o primeiro payout |
| Mínimo para pedir | Conta em lucro, sem ordens abertas |
| Capital máximo | $400 000 em funded simultâneo |

### 1.5 Plataformas e Broker Backend

- **Plataformas:** MT4, MT5, cTrader
- **Backend:** Não divulgado oficialmente (contas demo simuladas — FTMO não é broker regulado)
- **Dashboard proprietário:** FTMO Account Manager (métricas, drawdown em tempo real)
- **Timezone servidor:** CET/CEST (Prague)

### 1.6 Setfile Recomendado para FTMO

```
// FTMO Funding Mode — 2-Step $100 000 (exemplo)
Risk_Per_Trade          = 0.5%          // 5% daily / 10 trades máx por dia
Daily_Loss_Cap          = 3.5%          // margem abaixo dos 5% FTMO
Max_Trades_Per_Day      = 7
News_Filter             = ON
News_Window_Minutes     = 30            // fechar tudo 30 min antes; abrir 30 min depois
Friday_Close_Hour       = 21:00 CET     // antes dos spreads alargarem
Weekend_Hold            = OFF           // conservador; technically permitido
SL_Required             = TRUE
Max_Open_Positions      = 5
Server_Requests_Guard   = TRUE          // não ultrapassar 1500/dia
Hedge_Between_Accounts  = DISABLED
HFT_Mode                = DISABLED
```

### 1.7 Armadilhas e Regras Nas Entrelinhas

1. **Equity vs. balance no daily DD:** A maioria dos traders pensa que o daily DD calcula com *balance* — calcula com *equity*. Uma posição de $4 800 em floating loss às 23:58 parece "ok" se amanhã esperamos um rebound — mas às 00:00 é um novo dia e essa loss já conta contra o novo daily limit.

2. **Meia-noite trap com posições abertas:** Se a posição de ontem fechou com +$3 000 mas tens uma nova posição open com -$5 000 de floating às 00:01 CET, o dia começa imediatamente na zona de violação.

3. **SL/TP que disparam durante news window:** Em funded account, um TP que execute durante a janela ±2 min de NFP viola o acordo — mesmo que não tenhas aberto a posição nesse momento.

4. **Forbidden "gap trading":** Abrir posições 2 horas antes de um mercado fechar (ex: Petróleo, índices asiáticos no fecho de sexta) é explicitamente proibido.

5. **Server requests limit de 2 000/dia:** Um EA com grid de muitas ordens modificando SL/TP constantemente pode atingir o limite rapidamente. Cada modificação de ordem conta.

6. **1% risk rule informal:** Reviews no Trustpilot e Reddit mencionam que payouts foram negados por FTMO por o trader ter arriscado >1% por trade de forma consistente — apesar de esta regra não estar claramente documentada como regra de breaking. Usar ≤1% por trade é mais seguro.

7. **Hedging entre contas:** Se tens múltiplas contas FTMO e usas hedging cruzado para "distribuir lucros entre dias" (prática conhecida como Best Day manipulation), é violação explícita.

### 1.8 Reputação 2025-2026

- **Trustpilot:** ~4.7/5 com 42 000+ reviews (Maio 2026)
- **Pontos positivos:** Payouts consistentes, reembolso de taxa, plataforma bem desenvolvida, Academy com recursos
- **Pontos negativos:** Regras de drawdown equity-based apanham traders desprevenidos; casos documentados de contas perdidas por spikes de mercado que tocaram equity limit brevemente; suporte descrito como repetitivo em casos de disputa
- **Reddit r/PropFirms:** Casos frequentes de "perdi a conta 1 minuto antes de um news event" — maioritariamente traders em funded accounts que esqueceram a janela ±2 min
- **Mudanças recentes:** FTMO introduziu o modelo 1-Step com 3% daily DD (mais restritivo); sem alterações grandes às regras core em 2025-2026

---

## 2. The5ers

**Site oficial regras:** https://help.the5ers.com/
**FAQ notícias:** https://help.the5ers.com/can-i-trade-during-news/
**Práticas proibidas:** https://help.the5ers.com/prohibited-trading-practices/

### 2.1 Modelos de Challenge e Contas

| Programa | Fases | Profit Target | Daily DD | Max DD | Leverage |
|----------|-------|---------------|----------|--------|----------|
| High Stakes | 2-Step | 8% + 5% | 5% | 10% | 1:100 |
| Hyper Growth | 1-Step | 10% | 3% | 6% | 1:30 |
| Bootcamp | 3-Step | 6% + 6% + 6% | 4% | 5% | 1:10 |

**Preços High Stakes (referência):**

| Conta | Taxa |
|-------|------|
| $5 000 | ~$95 |
| $25 000 | ~$275 |
| $100 000 | ~$995 |

O programa High Stakes começa em $19 para a fase de avaliação menor — o modelo de preços é escalonado por etapas de crescimento de conta (unique: a conta *cresce* com os lucros, não se pede mais dinheiro).

**Tempo limite:** Ilimitado em todos os programas.
**Plataforma:** MT5 Hedge (exclusivo).

### 2.2 Regras de Drawdown

#### Daily Drawdown

- **High Stakes:** 5% da equity de início do dia (o "higher of balance or equity" no início do dia)
- **Hyper Growth:** 3%
- **Bootcamp:** 4%
- **Cálculo:** Baseado em equity corrente vs. equity de início de sessão. O floor diário é definido no *closing equity* ou *balance* do dia anterior — o que for mais alto
- **Reset:** Não especificado explicitamente como CET; alinhado com o broker backend
- **Floating loss:** Incluída no cálculo

#### Maximum Drawdown

- **High Stakes:** 10% do balance inicial (floor estático)
- **Hyper Growth:** 6%
- **Bootcamp:** 5%
- **Tipo:** **Estático** — o floor nunca sobe com os lucros. Diferente de muitas outras firms
- **Exemplo (High Stakes $10 000):** Floor em $9 000 permanentemente; se conta cresce para $13 000, floor continua $9 000

> **Regra única The5ers:** O drawdown é calculado sobre o *equity atual* × percentagem — não sobre o saldo inicial. Isto significa que o drawdown amount em dólares aumenta proporcionalmente com os lucros, dando mais "espaço" em termos absolutos.
>
> Fórmula: `Stop-out = Current Equity × (1 − DD%)`
> Exemplo: $10 300 de equity × (1 − 10%) = floor em $9 270 (não $9 000)

#### Consistency Rule

- **High Stakes:** Mínimo 3 *dias lucrativos* por fase (closed profit positivo ≥ 0.5% do balance inicial)
- **Hyper Growth / Bootcamp:** Sem consistency rule formal documentada
- **Sem best day rule** nas firmas tradicionais

### 2.3 Regras sobre EAs e Estratégias

| Prática | Permitido? |
|---------|-----------|
| EAs / Automated Trading | **Sim**, sem pré-aprovação (MT5 Hedge) |
| EAs third-party (comerciais) | **Não** — trader tem de possuir o source code |
| Copy trading entre traders | **Proibido** |
| Copy trading (conta própria) | **(verificar)** — policy pouco clara |
| HFT (duração trades segundos ou menos) | **Proibido** |
| Tick scalping | **Proibido** |
| Scalping normal | Permitido |
| News trading — High Stakes | Janela ±2 min: abertura de posições resulta em **dedução de lucros** (não terminação) — regra implementada em Julho 2024 |
| News trading — Hyper Growth | Permitido (exceto bracketing) |
| News trading — Bootcamp | Permitido (exceto bracketing) |
| Bracketing de news (pending orders em ambos os lados) | **Proibido** em todos os programas |
| Weekend holding | Permitido (swaps aplicáveis, especialmente índices) |
| Martingale | Não explicitamente mencionado como proibido |
| Grid trading | Não explicitamente mencionado, mas bulk trading proibido |
| Hedging (mesma conta) | **(verificar)** — não especificado claramente |
| Hedge arbitrage | **Proibido** |
| EA de rollover scalping | **Proibido** |

**Evento major High Stakes — janela ±2 min:**
Posições abertas *dentro* da janela → lucros dessas posições são deduzidos. Posições abertas *antes* da janela podem permanecer abertas através do evento.

### 2.4 Modelo de Payout

| Parâmetro | High Stakes | Hyper Growth | Bootcamp |
|-----------|-------------|--------------|---------|
| Profit split inicial | 80% | 50% | 50% |
| Profit split máximo | 100% | 100% | 100% |
| Primeiro payout | 14 dias após funded | 14 dias | 14 dias |
| Frequência | Bi-semanal | Bi-semanal | Bi-semanal |
| Reembolso taxa | Com 1.º payout | Com 1.º payout | Com 1.º payout |
| Scaling | 10% balance increase por milestone | Crescimento de conta até $4M | Progressão por fases |

### 2.5 Plataformas e Broker Backend

- **Plataformas:** MT5 Hedge (principal); cTrader disponível em alguns programas
- **Broker backend:** Não divulgado publicamente
- **Dashboard:** The5ers proprietary portal (métricas de drawdown, performance)

### 2.6 Setfile Recomendado para The5ers

```
// The5ers Funding Mode — High Stakes $25 000 (exemplo)
Risk_Per_Trade          = 0.5%
Daily_Loss_Cap          = 3.5%          // margem abaixo dos 5% High Stakes
Max_Trades_Per_Day      = 7
News_Filter             = ON
News_Window_Minutes     = 10            // fechar/não abrir 10 min antes e depois
News_Mode               = NO_NEW_ORDERS // não fechar posições existentes
Friday_Close_Hour       = 21:00
Weekend_Hold            = OFF           // conservador
EA_Own_Source_Only      = TRUE          // verificar conformidade
Rollover_Scalp          = DISABLED
Bracket_News            = DISABLED
HFT_Mode                = DISABLED
```

### 2.7 Armadilhas e Regras Nas Entrelinhas

1. **Source code requirement:** É a regra mais "escondida" da The5ers. Usar um EA comercial de terceiros (ex: comprado no MQL5 Market) viola os termos, mesmo que o EA seja perfeitamente legal e conservador. O trader *tem* de ser o dono/desenvolvedor do código-fonte.

2. **Mudança de July 2024 na news rule (High Stakes):** A regra mudou de "terminação de conta" para "dedução de lucros" nas posições abertas ±2 min de eventos. Muitas fontes antigas ainda descrevem a regra antiga — verificar data dos artigos.

3. **Crescimento de conta ≠ crescimento de floor:** No modelo de equity-based drawdown, conforme a conta cresce, o floor em dólares sobe proporcionalmente — o que é positivo, mas pode criar uma falsa sensação de segurança.

4. **Bulk trading proibido:** Ter muitas posições abertas em simultâneo pode ser sinalizado como "bulk trading". Sem definição quantitativa precisa no T&C — risco de interpretação subjetiva.

5. **EA sharing entre traders:** Se o mesmo EA with identical parameters for usado por múltiplos traders da The5ers, é proibido mesmo que cada um o tenha "comprado individualmente" — a proibição é sobre a *identidade das posições*, não sobre a propriedade do software.

### 2.8 Reputação 2025-2026

- **Trustpilot:** 4.8/5 com 26 000+ reviews — uma das avaliações mais altas do sector
- **Pontos positivos:** Modelo de conta que cresce com lucros (sem "reset"), sem tempo limite, suporte consistentemente elogiado, reembolso de taxa
- **Pontos negativos:** Requisito de source code elimina praticamente todos os EAs comerciais; spreads relatados como mais altos do que algumas concorrentes; capital inicial baixo (High Stakes começa em $5 000 apenas)
- **Reddit r/PropFirms:** Geralmente bem avaliada; queixas ocasionais sobre o requisito de source code dos EAs que surpreende traders habituados a outras firms

---

## 3. E8 Markets

**Site oficial regras:** https://e8markets.com/compare-account-challenges
**Rules overview:** https://proptradingvibes.com/blog/e8-markets-rules-overview

### 3.1 Modelos de Challenge e Contas

| Modelo | Fases | Profit Target | Daily DD | Max DD |
|--------|-------|---------------|----------|--------|
| E8 One (1-Step) | 1 fase | 6% | 3%–9.2%* | 4%–14%* |
| E8 Classic (2-Step) | 2 fases | 8% + 4% | 3%–7%* | 6%–14%* |
| E8 Track (3-Step) | 3 fases | 8% + 4% + 4% | 3%–7%* | 6%–14%* |
| E8 Track 1:1 (3-Step) | 3 fases | 5% + 5% + 5% | 3%–8%* | 3%–8%* |
| E8 Signature | 2-Step variante | 8% + 4% | Sem hard DD (pause 2%) | Depende config |
| E8 Futures | 3 modelos | 4.5%–16% | Variável | Variável |

*Os valores de DD são configuráveis pelo trader no momento da compra — mais DD = taxa mais alta.

**Preços (referência E8 Classic):**

| Conta | Taxa mínima |
|-------|------------|
| $5 000 | $59 |
| $25 000 | ~$200 |
| $100 000 | ~$600 |
| $200 000 | ~$1 228 |

**Contas disponíveis:** $5 000 a $400 000 (podendo escalar até $1 000 000).

### 3.2 Regras de Drawdown

#### Daily Drawdown

**E8 One / Classic / Track:**
- **Valor:** 3% (configuração padrão) a 9.2% (configuração mais liberal)
- **Cálculo:** Equity intraday vs. balance de início do dia — **trailing intraday**
- **Fórmula:** A cada novo high-water mark em lucros fechados, o floor diário sobe imediatamente
- **Reset:** Baseado em sessão de trading (market close / abertura do dia seguinte)
- **Floating loss:** Incluída no cálculo

**E8 Signature:**
- **Sem hard daily loss limit** — em vez disso, existe um **daily "pause" de 2%**
- Se o equity cair 2% do balance de início do dia, o trading é automaticamente *pausado* até ao dia seguinte
- Conta não é terminada — apenas pausa e retoma automaticamente
- Muito mais trader-friendly para swing traders

#### Maximum Drawdown

**E8 One / Classic / Track:**
- **Tipo:** **Trailing intraday** — o floor sobe com cada novo lucro fechado em tempo real
- Quando os lucros fechados acumulados atingem o valor do DD%, o floor fica estático (*lockup*)
- **Exemplo ($100 000, 8% max DD):** Floor começa em $92 000. Cada $1 000 de lucro fechado sobe o floor $1 000. Quando lucros chegam a $8 000, floor fica preso em $100 000 para sempre

**E8 Signature:**
- **EOD trailing** — o floor apenas atualiza no fecho do dia, ignorando oscilações intraday
- Mais favorável para swing traders que toleram drawdowns intraday temporários

#### Consistency Rule (Best Day Rule)

- Aplica-se **apenas nas contas funded** (E8 Trader), não durante avaliação
- **E8 One / Classic / Track:** Nenhum dia pode representar mais de **40%** dos lucros totais
- **E8 Signature:** Máximo de **35%** por dia (mais restritivo)
- **Consequência:** Não é account termination — impossibilita pedir payout até o rácio melhorar (igual ao FTMO Best Day Rule)
- **Mínimo de dias para payout:**
  - 1.ª vez: 3 dias lucrativos (≥0.5% net PnL diário)
  - Subsequentes: 5 dias lucrativos

### 3.3 Regras sobre EAs e Estratégias

| Prática | Permitido? |
|---------|-----------|
| EAs (automated trading) | **Sim**, com condições |
| EAs shared entre utilizadores | **Proibido** — estratégia idêntica em múltiplas contas = terminação |
| Trades com duração < 1 min | Máx. **50%** do total de trades (anti-HFT rule) |
| Server requests/dia | Máximo **2 000** |
| Copy trading entre contas | **Proibido** |
| HFT / latency arbitrage | **Proibido** |
| Arbitrage | **Proibido** |
| Hedging entre contas | **Proibido** |
| Hedging mesma conta | Permitido |
| News trading (Evaluation) | Sem restrições |
| News trading (E8 One/Classic/Track funded) | Janela ±**5 min** — não abrir nem fechar ordens |
| News trading (Signature) | Sem restrições em qualquer fase |
| Weekend holding (E8 One/Classic) | Permitido |
| Weekend holding (Signature Forex) | Fechar antes das 23:00 server time |
| Weekend holding (Signature Futures) | Intraday apenas — force-close às 15:10 CT |
| Scalping | Permitido (desde que < 50% trades < 1 min) |
| Martingale / Grid | Não explicitamente proibido, mas "hyperactivity" monitorizada |
| Stop loss obrigatório | Não especificado explicitamente |

### 3.4 Modelo de Payout

| Parâmetro | Valor |
|-----------|-------|
| Profit split inicial | 80% (standard); configurável até 100% |
| Profit split máximo | 100% (após 10 dias lucrativos) |
| Progressão | +10% por dia lucrativo até 100% |
| Primeiro payout | 8 dias após primeiro trade no funded |
| Frequência | Cada 14 dias |
| Payout processing | 2–5 dias úteis (bank); 1–3 dias (crypto) |
| Buffer non-withdrawable | Igual ao DD do EOD dynamic — não pode ser levantado |
| Capital máximo | $400 000 funded ($1 000 000 via scaling) |
| Reembolso taxa | Não especificado explicitamente — **(verificar)** |

**Caps de payout iniciais por tamanho de conta:**
- $50 000: $1 200/transação até $6 000 acumulado
- $100 000: $2 400/transação até $12 000 acumulado
- $200 000–$400 000: $10 000 nas primeiras 2 transações, depois sem cap

### 3.5 Plataformas e Broker Backend

- **Plataformas:** MatchTrader (recomendado), MT5, cTrader, TradeLocker
- **Nota USA:** MT5 e cTrader não disponíveis para traders norte-americanos (restrição regulatória)
- **Broker backend:** Não divulgado publicamente

### 3.6 Setfile Recomendado para E8 Markets

```
// E8 Markets Funding Mode — E8 Classic $100 000 (standard config 8% DD)
Risk_Per_Trade          = 0.6%          // 8% max DD / ~13 trades antes do floor fixar
Daily_Loss_Cap          = 2.0%          // bem abaixo dos 3% daily DD padrão
Max_Trades_Per_Day      = 5
Min_Trade_Duration_Secs = 70            // >50% dos trades devem durar >60s
News_Filter             = ON
News_Window_Minutes     = 15            // margem acima dos 5 min oficiais
Friday_Close_Hour       = 20:00
Weekend_Hold            = OFF
Server_Requests_Guard   = TRUE          // limite 1500/dia
Hedge_Between_Accounts  = DISABLED
HFT_Mode                = DISABLED
Max_Same_Strategy_Copies = 1            // não partilhar EA com outros utilizadores
```

### 3.7 Armadilhas e Regras Nas Entrelinhas

1. **Trailing intraday DD:** O E8 usa trailing intraday — cada lucro *fechado* imediatamente eleva o floor. Isto é diferente do FTMO (floor estático). Depois de lucrar $4 000 num dia, o floor sobe $4 000 — uma reversão subsequente é medida contra o novo floor mais alto, não o original.

2. **Buffer não levantável:** E8 bloqueia um valor equivalente ao EOD dynamic DD como buffer — esse dinheiro não pode ser retirado. Se o buffer é de $8 000, o saldo "disponível" para levantar é saldo − $8 000.

3. **Caps de payout iniciais:** Nos primeiros payouts, existe um cap por transação (ex: $1 200 máx. para conta de $50 000). Só depois de atingir o threshold acumulado é que o cap desaparece.

4. **Regra dos 50% trades < 1 min:** Um EA agressivo de scalping com muitas posições curtas pode violar esta regra sem o trader perceber. Implementar um timer mínimo de posição de 65-70 segundos no EA.

5. **EA partilhado = terminação:** Usar o mesmo EA (com mesmos settings) em várias contas E8 de utilizadores diferentes — mesmo que compraram individualmente — é proibido. A E8 monitoriza padrões de trading idênticos entre contas.

6. **Payout day minimum:** O primeiro payout requer apenas 3 dias lucrativos, mas cada dia tem de ter ≥0.5% de net PnL. Um dia com 0.1% não conta.

### 3.8 Reputação 2025-2026

- **Trustpilot:** 4.3/5 com 3 000+ reviews (volume mais baixo dos Tier 1)
- **Pontos positivos:** Modelo de DD configurável é único no sector; Signature com daily pause em vez de hard limit é favorável para swing; fast payouts (8 dias)
- **Pontos negativos:** Reviews negativas mencionam "banned for being profitable" — acusações de terminação arbitrária de contas lucrativas; caps de payout iniciais frustrantes para contas maiores; trailing intraday DD apanha traders habituados a trailing EOD
- **Reddit r/PropFirms:** Mixed. Casos documentados de traders com múltiplos payouts bem-sucedidos ao lado de outros que reportam terminação após primeiro grande lucro — padrão comum a firms que suspeitem de estratégias "data mining" ou copiadas

---

## 4. FundedNext

**Site oficial:** https://fundednext.com/stellar-model
**Help Center regras:** https://help.fundednext.com/
**News trading:** https://help.fundednext.com/en/articles/10701685-is-news-trading-allowed-in-the-stellar-2-step-account
**Estratégias proibidas:** https://help.fundednext.com/en/articles/8020351-what-are-the-restricted-prohibited-trading-strategies

### 4.1 Modelos de Challenge e Contas

| Modelo | Fases | Profit Target | Daily DD | Max DD | Notas |
|--------|-------|---------------|----------|--------|-------|
| Stellar 2-Step | 2 fases | 8% + 5% | 5% | 10% | Mais equilibrado |
| Stellar 1-Step | 1 fase | 10% | 3% | 6% | Mais rápido, mais caro |
| Stellar Lite | 2 fases | 8% + 4% | 4% | 8% | Intermédio |
| Express (Legacy) | Variável | Variável | Variável | Variável | Modelo antigo |

**Preços Stellar 2-Step (referência):**

| Conta | Taxa (reembolsável) |
|-------|---------------------|
| $6 000 | $59.99 |
| $15 000 | ~$109 |
| $25 000 | ~$179 |
| $50 000 | ~$299 |
| $100 000 | ~$549 |
| $200 000 | $1 099.99 |

**Tempo limite:** Ilimitado.
**Nota especial:** FundedNext paga **15% dos lucros do challenge** mesmo durante a fase de avaliação (antes de ser funded). Único desta forma no mercado.

### 4.2 Regras de Drawdown

#### Daily Drawdown

- **Stellar 2-Step:** 5% do balance inicial da conta
- **Stellar 1-Step:** 3%
- **Stellar Lite:** 4%
- **Fórmula:** `Daily Loss = Closed Trades Results + Open Floating P/L (do dia)`
- **Reset:** 00:00 server time. Servidor em **GMT+2** (horário padrão) ou **GMT+3** (DST — verão)
- **Base de cálculo:** Balance *inicial da conta* (não balance corrente, não equity do dia anterior)
- **Nota FundedNext (confirmado em tweet oficial):** Se tens uma posição em lucro aberta de um dia para o outro, para o cálculo do daily DD do dia seguinte usa-se o *balance fechado no fim do dia*, não a equity que inclui o lucro flutuante

**Armadilha do midnight:** Se uma posição open passa por 00:00 server time com floating loss que, somada a trades fechados do novo dia, excede o daily limit → violação imediata no novo dia.

#### Maximum Drawdown

- **Stellar 2-Step:** 10% do balance inicial (floor estático — nunca sobe)
- **Stellar 1-Step:** 6%
- **Stellar Lite:** 8%
- **Tipo:** **Estático** — floor fixo desde o início, não trailing

#### Consistency Rule

A FundedNext tem um modelo único e variável — ver tabela:

| Produto | Challenge | Funded Account |
|---------|-----------|----------------|
| Stellar CFD (todos os modelos) | Sem regra | Sem regra |
| Bolt Futures | 40% best day | 40% best day |
| Rapid Futures | Sem regra | 40% best day |
| Legacy Futures | 40% best day | **Removido** em Abril 2026 |

> Para os EApacksMT5 (foco em CFD/Forex no Stellar), **não existe consistency rule** — nem no challenge nem na conta funded. Esta é uma vantagem significativa da FundedNext para EAs.

**Mínimo de dias de trading:**
- Stellar 2-Step: **5 dias** por fase (1 trade fechado ou aberto por dia)
- Stellar 1-Step: **2 dias**
- Stellar Lite: **5 dias** por fase

### 4.3 Regras sobre EAs e Estratégias

| Prática | Permitido? |
|---------|-----------|
| EAs (automated trading) | **Sim**, sem pré-aprovação |
| Copy trading (conta própria) | Permitido |
| Copy trading (entre traders diferentes) | **Proibido** (incluindo família) |
| HFT | **Proibido** |
| Tick scalping | **Proibido** |
| Grid trading | **Proibido** |
| Arbitrage | **Proibido** |
| Latency trading | **Proibido** |
| Hedging (mesma conta) | Permitido |
| Hedging (entre contas) | **Proibido** |
| News trading (challenge) | Sem restrições |
| News trading (funded Stellar) | "News Reward Share Rule" ±**5 min**: apenas **40% dos lucros contam**; 100% das perdas contam |
| Weekend holding | Permitido ("hold as long as you want, even on weekends") |
| Martingale | Não explicitamente mencionado — monitorizado como "gambling behavior" |
| Overleveraging / "All-In" | **Proibido** |
| Quick Strike Method | **Proibido** |
| Server requests/dia | Máximo **2 000** |
| VPN/VPS | Recomendado; IP único exigido |

**Detalhes da News Reward Share Rule (funded Stellar):**
- Janela: 5 minutos *antes* até 5 minutos *depois* de cada evento high-impact
- Lucros de posições abertas ou fechadas nessa janela contam apenas a **40%** para o objetivo
- Perdas nessa janela contam a **100%**
- Se uma posição parcial é fechada, a ordem *inteira* é afetada
- Eventos: apenas eventos de "tier 1" / "red folder" em calendário económico (ex: NFP, Fed Rate, CPI major)

### 4.4 Modelo de Payout

| Parâmetro | Valor |
|-----------|-------|
| Profit split challenge | 15% dos lucros gerados durante o challenge |
| Profit split funded | Até 95% (base; com add-ons pode chegar a 95%) |
| Primeiro payout (Stellar 2-Step) | 21 dias após início do funded |
| Primeiro payout (Stellar 1-Step) | 5 dias |
| Garantia de processamento | 24 horas ou FundedNext paga $1 000 de compensação |
| Frequência | On-demand (após período mínimo) |
| Plataformas de payout | Rise, crypto, outros |
| Reembolso taxa challenge | Incluído no 1.º payout |
| Capital máximo | $200 000 (single funded); escalável |

### 4.5 Plataformas e Broker Backend

- **Plataformas:** MT4, MT5, cTrader, DXTrade **(verificar disponibilidade atual)**
- **Nota:** Alguns utilizadores reportam slippage diferente entre challenge e funded — spreads mais alargados no funded durante eventos news
- **Timezone servidor:** GMT+2 (inverno) / GMT+3 (verão DST)

### 4.6 Setfile Recomendado para FundedNext

```
// FundedNext Funding Mode — Stellar 2-Step $100 000
Risk_Per_Trade          = 0.5%
Daily_Loss_Cap          = 3.5%          // margem abaixo dos 5%
Max_Trades_Per_Day      = 7
News_Filter             = ON
News_Window_Minutes     = 10            // 5 min oficial + 5 min buffer
News_Mode               = NO_OPEN_CLOSE // não abrir nem fechar na janela
Friday_Close_Hour       = 21:00
Weekend_Hold            = OFF           // permitido mas conservador
Hedge_Between_Accounts  = DISABLED
HFT_Mode                = DISABLED
Grid_Trading            = DISABLED
Max_Server_Requests_Day = 1500
```

### 4.7 Armadilhas e Regras Nas Entrelinhas

1. **40% news reward penalty:** A maioria dos traders pensa que news trading é proibido na FundedNext. Não é — mas o lucro conta apenas a 40% e a perda a 100%. Isto cria uma assimetria que elimina qualquer edge estatístico nas posições de news. Um EA que faça news trading no funded Stellar está efetivamente a trabalhar com odds desfavoráveis.

2. **Midnight trap (GMT+2/3):** O reset do daily DD é às 00:00 *server time*, que no verão é GMT+3 (uma hora à frente de UTC). Traders portugueses estão em GMT+1 (verão) — isto significa que o reset acontece às 01:00 hora local portuguesa no verão. Configurar news filter e horários do EA com base no server time, não horário local.

3. **Slippage funded vs. challenge:** Múltiplas reviews mencionam que spreads são mais alargados na conta funded do que no challenge, especialmente em XAUUSD durante news. Isto pode transformar uma estratégia lucrativa no challenge em uma ligeiramente deficitária no funded.

4. **XAUUSD leverage surprise 2026:** Em início de 2026, a FundedNext reduziu a alavancagem disponível em XAUUSD sem aviso prévio para algumas contas — vários traders foram apanhados com position sizing incorreto. Verificar leverage atual antes de cada challenge.

5. **Copy trading entre contas pessoais:** Permitido (única firm Tier 1 que permite explicitamente), mas com IP único. VPS diferente por conta ou pelo menos IPs diferentes.

6. **30 dias sem trades = expiração:** Contas sem actividade por 30 dias consecutivos são desactivadas automaticamente.

### 4.8 Reputação 2025-2026

- **Trustpilot:** 4.5/5 com 62 000+ reviews (maior volume das firms Tier 1)
- **Payouts verificados:** $284.6M+ em payouts totais verificados em 2025; top payout individual $346 837
- **Garantia 24h:** Benchmark do sector — compensação de $1 000 se payout demorar mais de 24h
- **Pontos negativos:** Slippage no funded mencionado frequentemente; XAUUSD leverage issue em 2026; contas terminadas "antes do payout" em reviews negativas; inconsistência de suporte
- **Reddit r/PropFirms:** Genericamente positiva; um dos melhores ratings relativos entre as grandes firms; criticas focam-se na diferença challenge/funded em termos de execução

---

## 5. FundingPips

**Site oficial:** https://fundingpips.com/
**Regras detalhadas:** https://proptradingvibes.com/blog/fundingpips-rules
**News trading:** https://propvator.com/blog/funding-pips-news-trading-rule/

### 5.1 Modelos de Challenge e Contas

| Modelo | Fases | Profit Target | Daily DD | Max DD | Notas |
|--------|-------|---------------|----------|--------|-------|
| 2-Step Standard | 2 fases | 8% + 5% | 5% | 10% | Mais popular |
| 2-Step Pro | 2 fases | 6% + 6% | 3% | 6% | Mais restritivo, mais rápido |
| 1-Step | 1 fase | 10% | 5% | 6% | Rápido, mais caro |
| Zero (Instant) | 0 (funded imediato) | Sem target | 3% | 5% trailing | Funded direto, regras mais rígidas |

**Preços (referência 2026):**

| Conta | Zero | 1-Step | 2-Step | 2-Step Pro |
|-------|------|--------|--------|-----------|
| $5 000 | $69 | $59 | $36 | $29 |
| $25 000 | ~$149 | ~$179 | ~$129 | ~$99 |
| $100 000 | $499 | $555 | $529 | $399 |

**Taxa reembolsada** após 4 payouts bem-sucedidos (não no primeiro payout como FTMO).
**Contas disponíveis:** $5 000, $10 000, $25 000, $50 000, $100 000.

### 5.2 Regras de Drawdown

#### Daily Drawdown

**2-Step Standard / 1-Step:**
- **Valor:** 5%
- **Base:** "higher value between equity and balance" — usa o valor mais alto entre equity corrente e balance de início do dia
- **Cálculo:** Intraday contínuo (inclui floating P/L)
- **Reset:** 00:00 CEST/CET (Central European Time — mesmo fuso que FTMO)
- **Armadilha "higher value":** Se tens um trade em +$2 000 de floating no início do dia, o anchor do daily DD sobe para balance + $2 000 — o que pode aumentar o risco de violação se o trade reverter

**2-Step Pro:**
- **Valor:** 3% — mais restritivo
- **Mesmo cálculo**

**Zero (Instant):**
- **Valor:** 3%
- **Cálculo especial:** 3% do "higher value between (a) daily starting balance ou (b) equity corrente em qualquer momento do dia"
- **Tipo:** Trailing intraday — à medida que equity sobe, o anchor sobe, aumentando dinamicamente o risco de violação

#### Maximum Drawdown

- **2-Step Standard:** 10% — **estático** (floor fixo desde início)
- **2-Step Pro:** 6% — estático
- **1-Step:** 6% — estático
- **Zero:** 5% — **trailing** (equity-based; floor sobe com cada novo high)

> O Zero é o único modelo FundingPips com trailing drawdown. Todos os outros são estáticos — mais favorável para swing traders.

#### Consistency Rule (funded Master accounts only)

- **2-Step On-Demand payout:** Máximo **35%** de um dia nos lucros do ciclo
- **Zero accounts:** Máximo **15%** (muito restritivo)
- **1-Step / 2-Step Weekly/Bi-weekly:** **(verificar)** — regras de consistency podem variar por modalidade de payout

### 5.3 Regras sobre EAs e Estratégias

| Prática | Permitido? |
|---------|-----------|
| EAs (trade/risk manager EAs) | **Sim** |
| EAs de terceiros (HFT/arbitrage) | **Proibido** — levam a account closure |
| HFT / latency arbitrage | **Proibido** |
| Tick scalping | **Proibido** |
| Copy trading | **Proibido** |
| Hedging | **Proibido** |
| Gap trading | **Proibido** |
| News trading (evaluation — 2-Step/1-Step) | Permitido sem restrições |
| News trading (funded Master — 2-Step/1-Step) | Lucros de trades ±**5 min** de eventos high-impact **não contam**; há exceção para trades abertos 5+ horas antes |
| News trading (Zero) | **Proibido** — janela alargada de ±**10 min** |
| Weekend holding (evaluation) | Permitido |
| Weekend holding (funded 2-Step/1-Step) | Permitido |
| Weekend holding (Zero) | **Proibido** — fechar antes do fecho de sexta |
| Martingale | Não explicitamente listado — monitorizado |
| Grid | Não explicitamente listado |
| Server activity excessiva | Monitorizada (sem threshold publicado) |

**Exceção importante para news trading (funded):**
> Trades abertos 5 ou mais horas *antes* de um evento high-impact e *fechados durante* a janela de ±5 min têm os lucros preservados — não são afetados pela regra.

### 5.4 Modelo de Payout

| Parâmetro | Valor |
|-----------|-------|
| Profit split (Weekly) | 60% |
| Profit split (Bi-Weekly) | 80% |
| Profit split (On-Demand) | 90% |
| Profit split (Monthly via Hot Seat) | 100% |
| Zero accounts | 95% (fixo, bi-weekly) |
| 2-Step Pro | 80% Weekly ou 80% Daily |
| Primeiro payout | Após 5 dias de trading |
| Mínimo para pedir payout | 1% do saldo inicial |
| Taxa reembolsada | Após 4 payouts completos |
| Hot Seat (elite) | 100% split, $2M capital, monthly bonuses |

**Scaling Plan (Hot Seat):**

| Nível | Requisitos | Recompensa |
|-------|-----------|-----------|
| Launchpad | 4 payouts + 10% lucro cumul. | +20% capital |
| Ascender | 8 payouts + 20% lucro cumul. | +30% capital |
| Trailblazer | 12 payouts + 30% lucro cumul. | +40% capital |
| Hot Seat | 16 payouts + 40% lucro cumul. | Capital dobrado, $2M, 100% split |

### 5.5 Plataformas e Broker Backend

- **Plataformas:** Match-Trader, TradeLocker, cTrader
- **Nota:** **MT5 NÃO disponível** na FundingPips — importante para utilizadores de EApacksMT5
- **Alternativa para EApacksMT5:** Match-Trader ou cTrader (verificar compatibilidade de EAs)
- **Broker backend:** Não divulgado

### 5.6 Setfile Recomendado para FundingPips

```
// FundingPips Funding Mode — 2-Step Standard $100 000
Risk_Per_Trade          = 0.5%
Daily_Loss_Cap          = 3.5%          // margem abaixo dos 5%
Max_Trades_Per_Day      = 7
News_Filter             = ON
News_Window_Minutes     = 15            // 5 min oficial + 10 min buffer
News_Exception          = ALLOW_IF_OPENED_5H_BEFORE  // aproveitar exceção
Friday_Close_Hour       = 21:00
Weekend_Hold            = OFF           // mesmo sendo permitido
Hedge_Mode              = DISABLED
Copy_To_Other_Accounts  = DISABLED
Platform_Note           = "FundingPips não suporta MT5 — usar Match-Trader ou cTrader"
```

### 5.7 Armadilhas e Regras Nas Entrelinhas

1. **MT5 não disponível:** Para utilizadores de EApacksMT5, a FundingPips não suporta MetaTrader 5. Os EAs terão de ser portados para cTrader ou Match-Trader, o que pode requerer desenvolvimento adicional.

2. **"Higher value" anchor no daily DD:** Se o EA tiver posições abertas em lucro no início de uma sessão, o anchor do daily DD desloca-se para cima. Uma reversão subsequente é medida contra um anchor mais alto, criando risco adicional não óbvio.

3. **Taxa reembolsada apenas após 4 payouts:** Ao contrário do FTMO (1.º payout), a FundingPips só reembolsa a taxa depois de 4 payouts. Isto implica que o break-even real está mais longe.

4. **Zero account: trailing DD + news proibido + 15% consistency:** O Zero combina as três regras mais restritivas simultaneamente. Não adequado para EAs conservadores — paradoxalmente, o "funded direto" é mais difícil de manter do que os modelos standard.

5. **Regra de 5 horas para news trading:** A exceção "aberto 5h antes" é valiosa mas requer que o EA registe o timestamp de abertura de cada posição e compare com o próximo evento news. Implementar esta lógica no filtro de news do EA.

6. **Sem MT5 = limite para EApacksMT5:** Verificar se a versão cTrader ou Match-Trader dos EAs existe antes de recomendar FundingPips a clientes.

### 5.8 Reputação 2025-2026

- **Trustpilot:** 4.5/5 com 52 000+ reviews
- **Payouts:** Documentados como rápidos (24h reportado frequentemente); consistência de pagamentos elogiada
- **Pontos negativos:** EA restrictions mais rígidas do que parece (HFT/arbitrage terminação imediata); a regra do Zero é mais restritiva do que o marketing sugere; sem MT5 é uma limitação real
- **Reddit r/PropFirms:** Geralmente positiva; destaque para a variedade de frequências de payout e o Hot Seat como incentivo de longo prazo

---

## 6. Tier 2 — Cobertura Leve

### 6.1 City Traders Imperium (CTI)

**Site:** https://citytradersimperium.com/

| Parâmetro | 1-Step | 2-Step |
|-----------|--------|--------|
| Profit target | 8% | 10% + 5% |
| Daily DD | Sem limite daily | 5% |
| Max DD | 5% trailing | 10% estático |
| Profit split | Até 100% | 80% → 100% |
| EAs | Permitidos (sem source code requirement) | Apenas own-source EAs |
| News trading | Proibido bracketing; news scalping bots proibidos | Idem |
| Hedging | Group hedging proibido | Group hedging proibido |
| Martingale | Proibido | Proibido |
| Arbitrage | Proibido | Proibido |
| Funded capital | Até $4M via scaling | Idem |
| Plataformas | MT4, MT5, cTrader | Idem |

**Nota relevante:** O 1-Step permite *qualquer* EA (sem necessidade de source code), o que é raro. O 2-Step restringe a own-source EAs — distinguir ao recomendar a clientes.

---

### 6.2 Lux Trading Firm

**Site:** https://luxtradingfirm.com/

| Parâmetro | Valor |
|-----------|-------|
| Max DD | 6% estático |
| Daily DD | Não especificado separadamente |
| Profit target | 10% |
| EAs | **Proibidos** (apenas EAs desenvolvidos pelo próprio trader) |
| HFT | **Proibido** (>2 500 server messages/24h = terminação) |
| News bracketing | **Proibido** |
| SL adjust ±30s news | **Proibido** |
| Stop loss obrigatório | **Sim** — em *todas* as posições, definido antes de entrar |
| Risco máx. por trade | 5% do saldo residual |
| Profit split | 80% |
| Payout | On-demand (instant withdrawals quando em lucro) |
| Fee | £199 (100% reembolsada) |
| Plataformas | MT4, TradingView, Trader Evolution |

**Nota:** A Lux requer stop loss obrigatório em todas as posições — EAs que operem sem SL são terminados. A regra de max 5% do saldo por trade é aplicada via distância SL, não valor nominal.

**MT5:** **Não confirmado** — Lux usa MT4, TradingView, Trader Evolution. **(verificar)**

---

### 6.3 Smart Prop Trader

**Site:** https://smartproptrader.com/

| Parâmetro | Valor |
|-----------|-------|
| DD calculado em | Balance (não equity) — mais favorável para swing |
| Profit target Phase 1 | 7.5% |
| Tempo Phase 1 | 50 dias |
| Tempo Phase 2 | 100 dias |
| Mínimo de dias | Nenhum |
| EAs | Permitidos, qualquer EA |
| Lot size | Sem limite |
| Plataformas | **(verificar)** |
| Baseado em | Texas, USA (fundada 2022) |

**Diferencial:** Balance-based drawdown (não equity) é particularmente útil para EAs de swing que toleram drawdowns intraday — a posição flutuante não conta para o DD até ser fechada.

---

### 6.4 Outras Firms Relevantes para Mercado UE/PT

| Firm | Destaque | Cautela |
|------|---------|---------|
| **Funded Trading Plus** | DD configurável, MT5, EAs livres | Volume de reviews baixo |
| **TopStep** (Futures) | Referência em futures, trailing DD | Apenas futures (CME) |
| **MyForexFunds** | Encerrado por ação regulatória CFTC/ASIC 2023 — **evitar** | Histórico negativo |
| **The Funded Trader** | Encerrou operações em 2024 — **evitar** | Fora do mercado |

---

## 7. Tabelas Comparativas

### Tabela 1 — Drawdown Comparado (Tier 1)

| Firm | Daily DD % | Cálculo Daily DD | Reset | Inclui floating? | Max DD % | Tipo Max DD | Profit Target | Consistency Rule |
|------|-----------|-----------------|-------|-----------------|----------|-------------|---------------|-----------------|
| **FTMO 2-Step** | 5% | Equity intraday | 00:00 CET | Sim | 10% | Estático | 10% + 5% | Não (Best Day Rule 1-Step) |
| **FTMO 1-Step** | 3% | Equity intraday | 00:00 CET | Sim | 10% | Estático | 10% | Best Day 50% |
| **The5ers High Stakes** | 5% | Equity vs. início sessão | Sessão | Sim | 10% | Estático (equity-based) | 8% + 5% | 3 dias lucrativos/fase |
| **E8 Classic** | 3% (padrão config.) | Intraday trailing | Market close | Sim | 8% (padrão) | Trailing intraday | 8% + 4% | 40% best day (funded only) |
| **E8 Signature** | Pause 2% (não hard) | EOD | EOD | Não (EOD only) | Trailing EOD | Trailing EOD | 8% + 4% | 35% best day (funded only) |
| **FundedNext Stellar 2-Step** | 5% | Balance inicial | 00:00 GMT+2/3 | Sim | 10% | Estático | 8% + 5% | Não (CFD Stellar) |
| **FundedNext Stellar 1-Step** | 3% | Balance inicial | 00:00 GMT+2/3 | Sim | 6% | Estático | 10% | Não (CFD Stellar) |
| **FundingPips 2-Step** | 5% | Higher equity/balance | 00:00 CET | Sim | 10% | Estático | 8% + 5% | 35% best day (on-demand payout) |
| **FundingPips Zero** | 3% | Trailing intraday | 00:00 CET | Sim | 5% | Trailing equity | Nenhum | 15% (muito restritivo) |

---

### Tabela 2 — Restrições EA Comparadas (Tier 1)

| Firm | EAs sem pré-aprovação | Source code próprio obrigatório | News trading (challenge) | News trading (funded) | Weekend holding | HFT/scalping | Hedging mesma conta | MT5 disponível |
|------|-----------------------|--------------------------------|--------------------------|----------------------|----------------|--------------|--------------------|----|
| **FTMO** | Sim | Não | Livre | ±2 min (standard); livre (swing) | Sim | Proibido | Sim (com limites) | Sim |
| **The5ers** | Sim | **Sim** | Livre | ±2 min HS (dedução); livre outros | Sim | Proibido | (verificar) | Sim |
| **E8 Markets** | Sim | Não (mas padrões únicos) | Livre | ±5 min (One/Classic); livre (Signature) | Sim (exceto Sig.Forex) | Proibido | Sim | Sim* |
| **FundedNext** | Sim | Não | Livre | ±5 min (40% lucros apenas) | Sim | Proibido | Sim | Sim |
| **FundingPips** | Sim (trade/risk EAs) | Não | Livre | ±5 min (lucros não contam) | Sim (exceto Zero) | Proibido | Proibido | **Não** |

*E8 Markets: MT5 restrito para traders nos EUA.

---

### Tabela 3 — Setfile Profile por Firm

| Firm | Risk/Trade % | Daily Cap % | News Filter | News Window | Weekend Hold | Notas especiais |
|------|-------------|-------------|-------------|-------------|--------------|-----------------|
| **FTMO 2-Step** | 0.5% | 3.5% | ON (funded) | ±30 min | OFF (conservador) | Server req < 1500/dia |
| **The5ers HS** | 0.5% | 3.5% | ON (High Stakes) | ±10 min | OFF | Only own-source EAs |
| **E8 Classic** | 0.6% | 2.0% | ON (funded) | ±15 min | OFF | Min 70s por trade; < 50% trades < 60s |
| **FundedNext Stellar 2-Step** | 0.5% | 3.5% | ON (funded) | ±10 min | OFF | Server time GMT+2/3; copy entre contas pessoais OK |
| **FundingPips 2-Step** | 0.5% | 3.5% | ON (funded) | ±15 min | OFF | **Não usar MT5** — usar cTrader/Match-Trader |

---

## 8. Setfile Universal "Funding Mode"

### Filosofia

O objetivo é criar um setfile que passe no modo mais conservador das **4 firmas mais restritivas** em simultâneo, respeitando a regra mais apertada de cada categoria. Firmas de referência: FTMO 1-Step (daily DD 3%, Best Day 50%), The5ers High Stakes (source code, 3 dias mínimos), E8 Classic (min trade duration, trailing DD), FundingPips 2-Step Pro (3% daily, 35% consistency).

### Parâmetros do Setfile Universal

```ini
;; ================================================================
;; EApacksMT5 — SETFILE UNIVERSAL "FUNDING MODE"
;; Versão: Maio 2026
;; Compatível com: FTMO, The5ers, E8, FundedNext, FundingPips
;; Plataforma: MT5 (adaptar para cTrader/Match-Trader se FundingPips)
;; ================================================================

[Risk Management]
Risk_Per_Trade_Percent      = 0.5        ; 0.5% por trade — respeita qualquer firma
Max_Open_Positions          = 3          ; Limitar exposição simultânea
Max_Trades_Per_Day          = 6          ; Conservador; evitar "bulk trading"
Daily_Loss_Cap_Percent      = 2.5        ; Usar a mais restritiva: 3% (FTMO 1-Step) − 0.5% buffer
Max_Drawdown_Cap_Percent    = 4.0        ; Floor de segurança bem abaixo do limite mais baixo (5% E8 default)
Stop_Loss_Required          = true       ; Obrigatório (Lux exige; boa prática universal)
Max_Risk_Per_Symbol         = 1.5        ; Max exposição numa só divisa/instrumento
Min_Risk_Reward_Ratio       = 1.5        ; Mínimo 1:1.5 para sustentar os dias mínimos exigidos

[Trade Duration]
Min_Trade_Duration_Seconds  = 70         ; >60s por trade (regra E8; 70s = margem de segurança)
Max_HFT_Trades_Percent      = 0          ; 0% trades < 60s (E8 permite até 50%, mas conservadoramente 0)

[News Filter]
News_Filter_Enabled         = true
News_Window_Before_Min      = 15         ; 15 min antes (acima dos 5 min E8/FundedNext/FundingPips)
News_Window_After_Min       = 15         ; 15 min depois
News_Impact_Level           = HIGH       ; Apenas eventos red/high-impact
No_New_Orders_During_News   = true
No_Close_Positions_News     = true       ; Não fechar na janela (evita FTMO ±2 min funded)
News_Calendar_Source        = ForexFactory ; ou Investing.com

[Session & Weekend]
Friday_Close_Hour_Server    = 21         ; Fechar tudo às 21:00 CET sexta-feira
Friday_Close_Minute         = 00
Saturday_Trading            = false
Sunday_Trading              = false
Weekend_Hold                = false      ; Não manter posições abertas no fim-de-semana

[Automation Safety]
Server_Requests_Per_Day_Max = 1500       ; Abaixo do limite de 2000 de FTMO/E8/FundedNext
EA_Unique_Instance          = true       ; Não partilhar settings com outras contas/utilizadores
Hedge_Between_Accounts      = false
Copy_Trade_To_Others        = false
Martingale_Enabled          = false
Grid_Trading_Enabled        = false
Arbitrage_Mode              = false
Latency_Exploit             = false

[Payout & Consistency]
Daily_Profit_Cap_Percent    = 1.5        ; Limitar lucro diário a 1.5% — respeita regra 35%/40% (1.5%/4%=37.5% — abaixo de 40%)
Spread_Max_Pips             = 3.0        ; Não entrar se spread > 3 pips (evitar news slippage)

[Logging]
Log_Daily_DD                = true
Log_Running_Trades          = true
Log_News_Events             = true
Alert_At_DD_Percent         = 2.0        ; Alertar quando DD diário atingir 2%
```

### Justificação de Cada Parâmetro

| Parâmetro | Valor | Justificação |
|-----------|-------|-------------|
| `Risk_Per_Trade_Percent = 0.5%` | Conservador mas produtivo | Com daily cap 2.5%, permite 5 trades com full loss antes de brechar — margem suficiente |
| `Daily_Loss_Cap = 2.5%` | 0.5% abaixo do 3% (FTMO 1-Step) | A firma mais restritiva é 3%; 0.5% de buffer absorve slippage e comissões |
| `Max_Drawdown_Cap = 4%` | Bem abaixo de 5% (menor encontrado) | Floor de segurança; detém EA antes de brechar qualquer firma |
| `Min_Trade_Duration = 70s` | Acima dos 60s da E8 | E8 exige >50% dos trades com ≥60s; 70s para todos elimina o risco |
| `News_Window = ±15 min` | Acima dos ±5 min (E8/FundedNext) e ±2 min (FTMO) | Buffer de 10 min sobre a regra mais apertada (±5 min) |
| `No_Close_Positions_News = true` | Previne violação FTMO funded ±2 min | FTMO: SL/TP que disparam durante janela = violação; melhor não fechar |
| `Friday_Close = 21:00 CET` | Antes do fecho de mercado europeu | Elimina risk de gaps de fim-de-semana; respeita todas as firms |
| `Weekend_Hold = false` | Conservador | FundingPips Zero proíbe; The5ers permite mas tem swaps altos |
| `Daily_Profit_Cap = 1.5%` | 1.5% / ~4% daily lucro típico = 37.5% | Abaixo da regra 40% E8 e 35% FundingPips; FundedNext não tem regra |
| `Server_Requests = 1500` | Abaixo de 2000 (FTMO/E8/FundedNext) | Margem de segurança de 25% |
| `Hedge = false` | Proibido em todas | Universal |
| `Martingale/Grid = false` | Proibido ou altamente monitorizado | Universal |

### Limitações do Setfile Universal

1. **The5ers source code:** O setfile assume que o EA foi desenvolvido pelo próprio utilizador. Verificar conformidade antes de usar na The5ers.
2. **FundingPips MT5:** Este setfile é para MT5 — não compatível com FundingPips (que não suporta MT5). Para FundingPips, exportar para cTrader ou Match-Trader equivalente.
3. **E8 Signature:** Este setfile é otimizado para modelos intraday. E8 Signature tem regras diferentes (EOD trailing, no daily hard limit) — pode ser mais liberal em alguns parâmetros.
4. **Performance trade-off:** Um setfile tão conservador produz retornos mais lentos. Para desafios com profit target de 10%, a uma taxa de 0.5% risco e R:R 1.5:1, são necessários aproximadamente 13–15 trades vencedores com 60% win rate. Adequado para estratégias com edge consistente.

---

## Notas Finais e Avisos

> **Verificação obrigatória antes de cada challenge:** As regras das prop firms mudam com frequência. FTMO, FundedNext e E8 alteram condições sem aviso prévio significativo. Verificar sempre as páginas oficiais de regras e T&Cs antes de iniciar qualquer novo challenge ou conta funded.

> **Data de referência deste documento:** Maio 2026. Regras verificadas com fontes oficiais e análises de terceiros de alta credibilidade até Abril-Maio 2026.

> **Itens marcados (verificar):** Alguns parâmetros não foram confirmados diretamente em fontes oficiais na data de redação. Identificados com a tag **(verificar)** ao longo do documento.

> **Para EApacksMT5:** A FundingPips não suporta MT5 — recomendar apenas se cliente tiver versão cTrader. The5ers exige source code próprio — recomendar apenas se o cliente for o desenvolvedor do EA. FTMO, FundedNext e E8 são as três firms com melhor compatibilidade para EAs MT5 de terceiros (com as devidas restrições de HFT/arbitrage).

---

*Fontes consultadas: ftmo.com, academy.ftmo.com, help.the5ers.com, e8markets.com, fundednext.com, help.fundednext.com, fundingpips.com, citytradersimperium.com, luxtradingfirm.com, tradingfinder.com, proptradingvibes.com, thetrustedprop.com, runvigil.app/rules/ftmo, Trustpilot (cada firma), Reddit r/PropFirms — Maio 2026*

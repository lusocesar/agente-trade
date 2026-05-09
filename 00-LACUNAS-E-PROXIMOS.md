# Lacunas, Contradições e Próximos Passos

> Mapa do que falta investigar, do que está marcado como "(verificar)" nos 9 ficheiros, e prioridades de research.
> **Atualizar à medida que verificações forem feitas.**

---

## A. Pontos "(verificar)" identificados nos ficheiros

### `research-brokers-ea-mt5.md`
- Spreads atuais de **XAUUSD, NAS100, SPX500** para IC Markets, Pepperstone, Tickmill — confirmar via [Myfxbook spreads](https://www.myfxbook.com/forex-broker-spreads)
- Vantage: aceita PT via ASIC/FCA ou só via VFSC Vanuatu?
- Programa de afiliação Tickmill — termos exatos

### `research-funding-mode-propfirms.md`
- **The5ers**: política de hedging na mesma conta
- **Lux Trading Firm**: suporta MT5?
- **FundingPips**: threshold exato de consistency rule (Weekly/Bi-weekly vs On-Demand)
- **E8 Markets**: preços exatos por configuração de DD escolhida

### `research-strategyquant-referencia-completa.md`
- Contagem exata de building blocks nativos (estimativa 200+)
- Suporte GPU no SQX
- Pareto Front como interface explícita
- NinjaTrader e JForex exporters em Build 143
- Estado atual do produto **Quantfier**

### `research-strategyquant-aprender.md`
- Preço atual do **StatOasis Algo Trading Masterclass**
- Link Discord SQX atualizado
- Estado atual de DQ Labs (Brasil) e StrategyQuant.com.ar
- Termos exatos do StrategyLab Free Course (trial)

### `research-concorrencia-packs-ea.md`
- ~~**Garantia exata EApacksMT5**~~ ✅ RESOLVIDO — confirmado 60 dias em `decisoes.md`
- Tráfego SimilarWeb dos concorrentes (Happy Forex, Forex Fury, EA Forex Code)
- Estado atual de **Asirikuy** (pode ter encerrado)

### `research-produtos-sqx-fiaveis.md` (novo — 2026-05-07)
- 3 DARWINs críticos (PSI, QMZ, SRBT) — verificar directamente em darwinex.com (requerem login)
- Tomas Nesnidal: confirmar se usa SQX ou Adaptrade Builder
- % real de EAs MQL5 de origem SQX (estimativa <0.5% confirmada; real pode ser 5-15%)

### `research-strategyquant-x.md`
- Preços exatos de cada edição SQX em 2026 (Pro: $1.490 vs $2.490)
- "Funding Mode" como feature nativa vs prática da comunidade
- Tomas Nesnidal como fundador (CONFIRMADO falso — fundador é **Maros Fric** segundo `referencia-completa.md`)

### `research-open-secrets-algo-trading.md`
- Taxa real de sucesso de cursos de algo trading (<5% — sem estudo primário)
- % EAs MQL5 rentáveis após 6 meses
- Padrões específicos de sessão Tokyo

---

## B. Contradições entre ficheiros

| Tópico | Ficheiro A | Ficheiro B | Resolução | Estado |
|---|---|---|---|---|
| Fundador SQX | `strategyquant-x.md`: "Martin Lembak/Tomas Nesnidal — verificar" | `referencia-completa.md`: "Maros Fric, 2010" | **Maros Fric correto.** Tomas Nesnidal é educador externo (Better System Trader). | ✅ RESOLVIDO 2026-05-06 — `strategyquant-x.md` corrigido |
| Sede SQX | `referencia-completa.md`: "Praga" | `strategyquant-x.md`: "Brno" | **Praga correto** segundo fonte primária mais recente. | ✅ RESOLVIDO 2026-05-06 — `strategyquant-x.md` corrigido |
| Preço SQX Pro | $1.290 → $1.490 → $2.490 (varia) | — | Confirmar em strategyquant.com/pricing antes de qualquer decisão | ⚠️ Pendente — verificação manual |
| The5ers EAs | `funding-mode-propfirms.md`: "exige source code" | `prop-firms-outreach.md` (em `projeto-mt5/`): "EAs sem pré-aprovação, A: ótimo" | Source code é a verdade atual. | ✅ RESOLVIDO 2026-05-06 — re-classificada para B (afiliação-only); Top 5 re-ordenado: FTMO, E8, FundedNext, The5ers (afiliação), CTI |
| Garantia EApacksMT5 | `concorrencia-packs-ea.md`: "60 dias mencionada" | `CLAUDE.md` projeto: "30 dias" | **60 dias** é o oficial (confirmado em `business/decisoes.md` 2026-05-05). CLAUDE.md já atualizado para 60 dias. | ✅ RESOLVIDO 2026-05-06 |

---

## C. Lacunas críticas (não cobertas por nenhum ficheiro)

### 🔥 Alta prioridade

1. **Tick data dedicado** — comparativo profundo Tick Data Suite vs Dukascopy vs Birt's vs JForex vs Darwinex tick data. Custos, qualidade, integração com SQX, processo passo-a-passo.
2. **MQL5 — entender o código exportado** — o utilizador é não-técnico. Precisa de saber editar parâmetros básicos (lots, magic number, time filter) sem ler código todo. Manual prático curto.
3. **News filter implementação** — APIs (ForexFactory parser, MQL5 Calendar, Forex Factory Calendar EA), código standard, como integrar em EAs já gerados pelo SQX.
4. **Estatística aplicada a backtests** — White's Reality Check, Deflated Sharpe Ratio, p-hacking, multiple testing correction. Como saber se 1 estratégia em 500 é edge real ou ruído.
5. **Walk-forward profundo dedicado** — anchored vs rolling vs cluster, parâmetros para cada timeframe, como interpretar WF efficiency, quando rejeitar mesmo com PF bom.

### 🟡 Média prioridade

6. **Portfolio construction profundo** — métodos de allocation (equal weight, risk parity, Kelly fracionado, ERC), correlação dinâmica vs estática, kill switch automatizado em código.
7. **Suporte ao cliente em packs digitais** — fluxos práticos (onboarding email sequence, FAQ, refund handling), benchmark com Forex Fury (Discord 26k) e ForexStore.
8. **Comunidades PT-PT/PT-BR** de algorithmic trading — onde divulgar EApacksMT5 sem ser spam, parceiros potenciais.
9. **Marketing legal de EAs UE** — MiFID II, ESMA, ASIC. Como copy/landing pages de Darwinex e Forex Smart Tools comunicam sem prometer. Frases-tipo seguras vs frases bandeira-vermelha.

### 🟢 Estratégica / opcional

10. **AI/LLM no fluxo SQX** — usar Claude/ChatGPT para gerar custom snippets, analisar equity curves, gerar variantes. Workflow Python integrado.
11. **Crypto via MT5** — viabilidade real, brokers que dão crypto via MT5 (não exchange), particularidades de funcionamento 24/7 vs gaps forex.
12. **Fiscalidade do trading em Portugal** — IRS, regime simplificado vs categoria E, modelo 38 (contas de broker estrangeiras), retenção na fonte.
13. **Order flow e dados alternativos** — o que vem aí no SQX 2026 (anunciado), data alternativa relevante para retail.
14. **Backtest forensics** — auditar se um backtest de terceiros (concorrente, vendedor) é confiável. Sinais de over-fitting visíveis no equity curve.

---

## D. Sobreposições intencionais entre ficheiros (NÃO consolidar)

Sobreposições propositais — cada ficheiro cobre o tópico de ângulo diferente:

| Tópico | Ângulos diferentes |
|---|---|
| Prop firms | `funding-mode`: regras precisas / `strategyquant-x.md` §5: integração SQX / `open-secrets` §2: realidade do modelo de negócio |
| Brokers | `brokers-ea-mt5.md`: comparativo prático / `open-secrets` §1: mecânica B-book vs A-book |
| VPS | `strategyquant-x.md` §6: workflow / `brokers-ea-mt5.md`: latência por broker / `open-secrets` §6: backup secundário |
| Anti-overfit | `strategyquant-x.md` §3: framework / `timeframes`: por TF / `open-secrets` §4: killer detection avançado |
| Money management | `strategyquant-x.md` §4: por mercado / `funding-mode-propfirms.md`: por firm / `referencia-completa.md` §8: opções no SQX |

---

## E. Próximas pesquisas sugeridas (priorizadas)

### Para fazer **já** (informa decisões esta semana)

1. **Tick data dedicado** (lacuna #1 acima) — afeta qualidade de todos os backtests
2. **News filter implementação** (lacuna #3) — sem isto não passas funded
3. **Walk-forward profundo** (lacuna #5) — diferença entre vender packs over-fit ou robustos

### Para fazer **logo a seguir** (constrói o EApacksMT5)

4. **Suporte ao cliente em packs digitais** (lacuna #7)
5. **Marketing legal de EAs UE** (lacuna #9)
6. **Comunidades PT-PT/PT-BR** (lacuna #8)

### Para fazer **quando houver tempo**

7. **Estatística aplicada** (lacuna #4)
8. **Portfolio construction** (lacuna #6)
9. **Fiscalidade PT** (lacuna #12)

### **Verificações** (15-30 min cada, alto valor)

- [ ] Spreads atuais XAUUSD/NAS100/SPX500 em Myfxbook
- [ ] Garantia oficial EApacksMT5 em decisoes.md
- [ ] Confirmar setfile compatibility com The5ers (existe forma sem source code?)
- [ ] Preço atual SQX Pro em strategyquant.com/pricing
- [ ] Discord SQX link atual em fórum oficial
- [ ] Política hedge The5ers
- [ ] MT5 support Lux Trading Firm

---

## F. Decisões a tomar com base no research existente

Sem precisar de mais research, decisões já possíveis:

1. **Excluir FundingPips do Funding Pack** (não suporta MT5)
2. **Re-classificar The5ers para "afiliação-only"** no outreach (não viável como canal de venda do pack)
3. **Brokers Top 3 a recomendar:** IC Markets, Pepperstone, Tickmill — atualizar materiais do EApacksMT5
4. **Não publicar Myfxbook** dos EAs do pack — alpha decay + manipulável
5. **Promover ativamente garantia 60 dias** — diferenciador real vs mercado
6. **Manter pricing atual** como entry barrier para mercado lusófono (até validar conversão)
7. **Workflow SQX:** adoptar 99% modeling + WFM 5 janelas (400d/100d) + filtros pré-validação (PF >1.3, ≥30 trades/ano) como standard

---

_Última atualização: 2026-05-06_

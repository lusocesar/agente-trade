# Síntese Executiva — Agente Trader & EApacksMT5

> **Compilação cruzada dos 8 ficheiros de research.** Se só leres um documento desta pasta, lê este.
> **Objetivo duplo:** (1) construir o agente trader algorítmico próprio, (2) informar decisões do EApacksMT5.

---

## 1. As 10 verdades duras (cross-cutting)

1. **Prop firms são casino estatístico.** 14% passam challenge, 7% chegam a payout, payout médio ≈ 4% do capital funded. FTMO faturou €329M / lucro €62.5M em 2024. O modelo só faz sentido como **canal de distribuição** dos packs, não como fonte primária de rendimento.
2. **Alpha decay é real.** Scalping intraday: 3–6 meses. Swing H4–D1: 1–3 anos. Publicar Myfxbook acelera o decay. Por isso vendedores sérios não publicam.
3. **Indicadores técnicos sozinhos não têm edge real** (Robot Wealth). Edge vem de risk premia, mispricings de forced sellers, ou microstructure — não de RSI/MACD.
4. **Sweet spot de timeframe é M30/H1.** M15 é marginal (ruído alto, custos relativos), H4 é robusto mas dá poucos trades. M1/M5 não são viáveis para retail.
5. **Mínimo absoluto: 30 trades/ano por estratégia, 200+ trades em 10 anos.** Abaixo disso é ruído estatístico, não edge.
6. **Out-of-sample obrigatório: 25–35% dos dados.** WFM com 5 janelas (400d IS + 100d OOS) é o standard que aparece consistentemente em fontes sérias (Hobbiecode, NoNonsenseTrader, StatOasis).
7. **A regra dos 6 meses:** EAs com 6+ meses de live track record já estão "queimados" do ponto de vista de vendabilidade — passaram a fase de descoberta.
8. **Prop firms não são "EA-friendly" como anunciam.** The5ers exige código fonte. FundingPips não suporta MT5. E8 tem trailing intraday DD diferente do FTMO. Cada uma exige setfile específico.
9. **80+ prop firms encerraram em 2024.** Setor em transformação. Não recomendar firms novas sem ≥18 meses de track record.
10. **Garantia de 30 dias é o standard de mercado.** 60 dias é diferenciador real e deve ser ativamente promovido.

---

## 2. Stack técnico recomendado (decisões já tomadas)

### Software
- **SQX Build 143+ (janeiro 2026)** — versão atual
- Edição **Pro** ($1.490–$2.490 — verificar) é o sweet spot. Ultimate só compensa se quiseres lifetime updates.
- **AlgoWizard** já incluído (reescrito no Build 143 com IA integrada)
- **QuantDataManager** incluído

### Dados
- **Tick Data Suite** OU **Dukascopy** para 99% modeling. Birt's data como alternativa.
- IS (in-sample) + OOS (out-of-sample) = 10 anos total mínimo.

### Hardware (CPU-bound)
- **Mínimo:** 8 cores / 32GB RAM
- **Recomendado:** 16+ cores / 64GB RAM (Monte Carlo intensivo come RAM)
- Bug histórico: SQX bloqueia em ~10GB em builds antigas — confirma Build 143 estabilidade.

### Live deployment
- **VPS:** Beeks (mais profissional), ForexVPS, FXVM
- **Localização:** o mesmo data center do broker (NY4 / LD4 / TY3) — latência <5ms
- **Sempre 2 VPS:** primário + backup (lição do `open-secrets`)

---

## 3. Brokers — TOP 3 para EApacksMT5

| Posição | Broker | Pontos fortes | Notas |
|---|---|---|---|
| **1** | **IC Markets** | Trustpilot 4.8/5 (46k reviews), Raw Spread EURUSD 0.10 pips + $7 RT, stop level 0, CySEC para PT/EU, NY4 server | Default recommendation |
| **2** | **Pepperstone** | Depósito €0, Trust Score 94/99, Razor account, FCA + ASIC | Para clientes que valorizam regulação dura |
| **3** | **Tickmill** | Comissão mais baixa ($6 RT), servidor LD4 (latência ótima para Europa) | Sweet spot custo total |

**A EVITAR para clientes UE/PT:**
- **Exness** — não aceita retail UE via CySEC; clientes ficam em entidade Seychelles, sem proteção ESMA
- **RoboForex** — apenas FSC Belize; relatos de bloqueios em "security reviews" 2025

---

## 4. Prop firms — onde fazer outreach (EApacksMT5)

Cruzando o research de outreach (`projeto-mt5/references/prop-firms-outreach.md`) com regras profundas (`research-funding-mode-propfirms.md`):

### Tier A — abordar primeiro
| Firm | Setfile compatível com Pack? | Nota crítica |
|---|---|---|
| **The5ers** | ⚠️ **NÃO sem código fonte** | Exige source code MQ5 dos EAs — incompatível com produto comercial. Re-classificar para "afiliação only" |
| **FTMO** | ✅ Sim com setfile defensivo | News rule ±2 min com SL/TP a violar; broker backend = PurpleTrading; reset DD às 00:00 CET |
| **E8 Markets** | ✅ Sim com setfile específico E8 | Trailing intraday DD ≠ FTMO estático; regra dos <60s para 50% trades é crítica |
| **FundedNext** | ✅ Sim | Sem consistency rule no Stellar CFD; news → 40% lucros (não proibição) |

### Tier B — re-avaliar
- **FundingPips** — **EXCLUIR**: não suporta MT5
- **CTI** — possível como canal de distribuição (têm loja própria de EAs)

### Estratégia recomendada
1. Registar afiliado em **FTMO + E8 + FundedNext** (saltar The5ers)
2. Acumular conversões durante 60-90 dias
3. **Depois** propor partnership B2B com posicionamento profissional

---

## 5. Workflow operacional SQX (resumo brutal)

```
DADOS (Dukascopy/TDS, 10 anos, 99% modeling)
   ↓
BUILDER (genético, 50-200 estratégias por session)
   ↓ filtros pré-validação: PF >1.3, Win/DD >6, ≥30 trades/ano, ≥200 trades total
   ↓
ROBUSTNESS (Monte Carlo → Parameter Sensitivity → Retest different data → WFA)
   ↓ rejeitar 99% (regra dos pros)
   ↓
PORTFOLIO (3-5 strategies, correlação <0.5, kill switch automático)
   ↓
DEMO (paralela à live, mínimo 30 dias)
   ↓
LIVE (VPS dedicado, magic numbers únicos, monitoring)
```

**Tempos:**
- Build a primeira estratégia: 2 semanas (com curso AlgoWizard)
- Portfolio em demo: 60-90 dias
- Live com confiança: 6+ meses

---

## 6. Insight crítico: mercado de produtos SQX fiáveis está vazio

Research `research-produtos-sqx-fiaveis.md` (2026-05-07):

- **Apenas 3 casos verificáveis** de produtos SQX com track record real ≥12 meses (todos via Darwinex):
  - SRBT Darwin (QuantMonitor) — DarwinIA Gold fev 2025
  - DARWIN QNZ (Hobbiecode) — 5 anos, +16.4% total (~3%/ano)
  - Quantified Models LAB — subscription €79/mês, sem Myfxbook público
- **0 EAs no MQL5 Market** com confirmação SQX + track record verificável
- **Educadores credíveis** (StatOasis, NoNonsenseTrader, Hobbiecode) **não vendem EAs prontos** — ensinam o método, guardam o output
- **95% das estratégias SQX falham em live** ao fim de semanas/meses (dado do fórum)
- **Conclusão:** quem tem edge real não a vende — o nicho de "pack acessível + track record + onboarding" está **praticamente vazio**

> ⚡ **Para o EApacksMT5:** a escassez é simultaneamente risco (difícil por razões estruturais) e oportunidade (sem concorrência direta transparente).

---

## 7. EApacksMT5 — recomendações estratégicas (cruzadas)

### Pricing
- **Atual:** €97 / €147 / €197 — abaixo da concorrência (Happy Forex €489 / EA Forex Code $275-375)
- **Decisão:** manter como **entry barrier baixa para mercado lusófono** (vantagem de posicionamento) OU subir para Trader €197 / Pro €297 a médio prazo
- **Não há concorrência identificada em PT-PT** — o ângulo é defensável

### Diferenciação (5 vetores)
1. **PT/UE first** — landing PT-PT, suporte PT, broker UE
2. **Multi-asset** — XAUUSD + EURUSD + USDCAD + SPX500 + NAS100 cobre forex + metais + indices americanos (raro num pack só)
3. **Prop-firm-ready** — Funding Extra Pack com presets para FTMO + E8 + FundedNext
4. **Garantia 60 dias** — acima do standard (30 dias) — promover ativamente
5. **Sem promessas vazias** — copy honesto vs concorrência saturada de "lucro garantido"

### Onboarding (copy do que funciona)
- Discord vs Telegram — Forex Fury tem 26k membros no Discord; é o benchmark
- Manual PDF + vídeo de instalação 15min (já planeado)
- Setfiles otimizados por broker top 3

### Marketing — promessas permitidas vs proibidas
Já documentado em `projeto-mt5/business/promessas-permitidas.md`. Reforçado pelo research:
- ❌ "Lucro garantido", "passa qualquer challenge", "HFT", "estratégia secreta"
- ✅ "Ferramenta pronta", "configurado para respeitar regras de funding", "manual incluído"
- **Anti-pattern de scam:** resultados só demo, broker exigido, identidade anónima, Martingale escondido

---

## 8. Os 5 vícios a evitar (compilados)

1. **Otimizar parâmetros até o backtest brilhar** — overfit garantido
2. **Publicar Myfxbook achando que é credenciamento** — alpha decay acelerado
3. **Ignorar GMT offset do servidor** — setfiles desencaixam em brokers diferentes
4. **Correr a mesma estratégia em 5 prop firms simultâneas sem perceber consistency rule** — execuções correlacionadas violam regras escondidas
5. **Achar que prop firm pass rate de 14% se aplica a "todos menos eu"** — viés cognitivo confirmado

---

## 9. Roteiro 30/60/90 dias — agente trader próprio

### Dias 1–30: Fundações
- [ ] Setup SQX Build 143 + Tick Data Suite + Dukascopy
- [ ] Curso **StrategyLab gratuito** (sq.academy)
- [ ] Curso **MasterClass Bundle** ($390, 24h) — inclui licença SQX 4 meses
- [ ] Primeiro projeto: H1 EURUSD com configurações da secção H1 do guia

### Dias 31–60: Validação
- [ ] WFM com 5 janelas (400d IS + 100d OOS)
- [ ] Monte Carlo + parameter sensitivity em todas as candidatas
- [ ] Retest cross-pair (mesma estratégia em GBPUSD, USDCAD)
- [ ] Selecionar 5 estratégias finais (de ~500 geradas)

### Dias 61–90: Portfolio e Live
- [ ] Compor portfolio com correlação <0.5 entre as 5
- [ ] Demo paralela em conta IC Markets ou Pepperstone (€500)
- [ ] Setup VPS (Beeks NY4 ou LD4)
- [ ] Magic numbers únicos por EA, monitoring básico
- [ ] Avaliar: passar para live se demo bater backtest dentro de tolerância

---

## 10. Custos reais (primeiro ano)

| Item | Custo |
|---|---|
| SQX Pro (one-time) | $1.490–$2.490 |
| MasterClass Bundle | $390 |
| Tick Data Suite | $97 |
| VPS (Beeks/ForexVPS, 12 meses) | $360 |
| Conta broker live (IC Markets, capital inicial) | $500–$1.000 |
| Broker demo + paper trading | $0 |
| **Total realista primeiro ano** | **$2.840–$4.340** |

A vantagem do EApacksMT5: **revender o trabalho do SQX** amortiza este investimento rapidamente. 50 packs Pro (€197) = €9.850.

---

## 11. Próximas decisões críticas (cross-cutting)

1. **Confirmar garantia 60 dias** em `decisoes.md` do EApacksMT5
2. **Verificar spreads atuais** XAUUSD/NAS100/SPX500 em Myfxbook (campos "(verificar)" no broker file)
3. **Confirmar política EA atual** dos 4 prop firms Tier A (regras mudam)
4. **Decidir sobre entrada em afiliado** de FTMO + E8 + FundedNext esta semana
5. **Re-avaliar inclusão de The5ers** no funding pack (exigência de source code)

Lacunas mais profundas em [`00-LACUNAS-E-PROXIMOS.md`](00-LACUNAS-E-PROXIMOS.md).

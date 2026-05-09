# Guia Comparativo de Brokers para EAs em MT5 — 2025/2026

> Versão: Maio 2026 | Idioma: PT-PT | Destino: EApacksMT5 e agente trader algorítmico
> Fontes: sites oficiais dos brokers, ForexBrokers.com, BestBrokers.com, TradersUnion, FXScouts, ForexPeaceArmy, Trustpilot, Myfxbook, Reddit r/Forex, fóruns MQL5.

---

## Índice

1. [Critérios de avaliação para EAs](#1-critérios-de-avaliação-para-eas)
2. [IC Markets](#2-ic-markets)
3. [Pepperstone](#3-pepperstone)
4. [Tickmill](#4-tickmill)
5. [FP Markets](#5-fp-markets)
6. [Eightcap](#6-eightcap)
7. [Exness](#7-exness)
8. [Vantage Markets](#8-vantage-markets)
9. [XM](#9-xm)
10. [Darwinex / Darwinex Zero](#10-darwinex--darwinex-zero)
11. [RoboForex](#11-roboforex)
12. [Outros brokers relevantes em 2025/2026](#12-outros-brokers-relevantes-em-20252026)
13. [Tabela-resumo comparativa](#13-tabela-resumo-comparativa)
14. [Spreads por par-chave — tabela detalhada](#14-spreads-por-par-chave--tabela-detalhada)
15. [TOP 3 para o EApacksMT5](#15-top-3-para-o-eapacksmt5)
16. [Brokers a EVITAR em 2025/2026](#16-brokers-a-evitar-em-20252026)
17. [Demo accounts — realismo vs ficção](#17-demo-accounts--realismo-vs-ficção)
18. [GMT offset, VPS e latência por broker](#18-gmt-offset-vps-e-latência-por-broker)
19. [Execução de EAs — particularidades técnicas](#19-execução-de-eas--particularidades-técnicas)
20. [Programa de afiliação / IB — sumário](#20-programa-de-afiliação--ib--sumário)

---

## 1. Critérios de avaliação para EAs

Ao escolher um broker para correr Expert Advisors em MT5, os factores críticos são, por ordem de importância:

1. **Custo total de execução** = spread médio + comissão por lote (ida e volta)
2. **Modelo de execução** — ECN/STP (A-book) vs Market Maker (B-book): os EAs de scalping e alta frequência funcionam muito melhor em A-book
3. **Latência** — distância física entre o servidor do broker e o servidor VPS. Cada milissegundo conta em scalping
4. **Política sobre EAs** — scalping, news trading, HFT, hedging, stop level mínimo
5. **GMT offset do servidor** — afecta directamente os indicadores baseados em sessões e as barras diárias
6. **Regulação** — especialmente para clientes UE/PT: CySEC, FCA, ASIC são os aceites de Tier-1
7. **Fiabilidade da plataforma MT5** — sem requotes, freezes durante notícias
8. **Depósito mínimo acessível** — relevante para iniciantes com €200-€1000
9. **Programa de afiliação** — para o modelo de negócio do EApacksMT5

---

## 2. IC Markets

### Identidade
- **Sede:** Sydney, Austrália (fundado em 2007)
- **Entidades reguladas:** ASIC (Austrália), CySEC (IC Markets EU Ltd, nº 362/18, Chipre), FSA (Seychelles)
- **Escala:** um dos maiores brokers de retail CFD do mundo; processa volumes na ordem de $20+ mil milhões/dia

### Tipos de conta
| Conta | Spread EURUSD (médio) | Comissão/lote (RT) | Depósito mínimo |
|---|---|---|---|
| Standard | 0.82 pips | $0 | $200 |
| Raw Spread (MT4/MT5) | 0.02–0.10 pips | $7.00 ($3.50/lado) | $200 |
| Raw cTrader | 0.02–0.10 pips | $6.00 ($3.00/lado) | $200 |

**Melhor para EAs:** Raw Spread (MT5). Custo total EURUSD: ~$3.70 por lote standard vs $8.20 na Standard.

### Spreads reais medidos (Raw Spread, médias 2024-2025)
| Par | Spread médio | Comissão (RT) | Custo total |
|---|---|---|---|
| EURUSD | 0.02–0.10 pips | $7.00 | ~$3.70/lote |
| GBPUSD | 0.23 pips | $7.00 | ~$5.80/lote |
| USDCAD | 0.25 pips | $7.00 | ~$5.33/lote |
| XAUUSD | ~0.10–0.15 pips | $7.00 | ~$8.50/lote **(verificar)** |
| NAS100 | ~0.5–1.0 pontos | $7.00 | **(verificar)** |
| SPX500 | ~0.3–0.5 pontos | $7.00 | **(verificar)** |

### Modelo de execução
**ECN/STP** — A-book. Agrega preços de 25 fornecedores de liquidez. Freeze level = 0 (ordens podem ser colocadas a qualquer distância). Sem requotes reportadas em condições normais.

### Latência e VPS
- **Servidor MT5:** Equinix NY4 (Nova Iorque)
- **Latência a NY4:** sub-1ms com VPS no mesmo datacenter (e.g., BeeksFX, ForexVPS NY4)
- **VPS gratuito:** disponível para clientes a partir de certo volume (verificar threshold actual)

### GMT offset
- **GMT+2** (inverno) / **GMT+3** (verão/DST americano). Ajuste automático em Março/Novembro.
- As barras diárias fecham às 00h00 horário do servidor = alinhado com o fecho de Nova Iorque (NY close candles) — óptimo para EAs diários.

### Política sobre EAs
- Scalping: **permitido**
- News trading: **permitido**
- HFT: **permitido**
- Hedging: **permitido**
- Stop level mínimo: **0 pips** (sem distância mínima obrigatória)

### Jurisdição / UE / Portugal
- Clientes da UE e Portugal são onboardados pela entidade **IC Markets (EU) Ltd** (CySEC)
- Leverage retail: **1:30** (forex majors), conforme ESMA
- Leverage profissional: até **1:500** (requer elegibilidade)
- Swap-free disponível (islâmico)

### Plataformas
MT4, MT5, cTrader, WebTrader, apps iOS/Android

### Depósitos e levantamentos
- Métodos: cartão de crédito/débito, transferência bancária (SEPA disponível), Skrill, Neteller, PayPal, crypto
- Velocidade: e-wallets instantâneo; transferência bancária 2-5 dias úteis
- Taxa de levantamento: sem taxa do lado IC Markets; banco/intermediário pode cobrar

### Swaps overnight
Competitivos. Swap-free disponível (conta islâmica sem juros overnight).

### Reputação 2025/2026
- **Trustpilot:** 4.8/5 (~46.000 reviews); 91% dão 5 estrelas
- **ForexBrokers.com Trust Score:** 83/99
- **ForexPeaceArmy:** maioritariamente positivo
- Pontos negativos reportados: aumento pontual no suporte ao cliente; casos isolados de demora em levantamentos

### Programa de afiliação / IB
- Rebate para IB: ~$1.60/lote (Raw Spread), ~0.32 pips (Standard), ~$0.40/lote (cTrader)
- Portal de IB dedicado: icmarketspartners.com
- **Adequado para EApacksMT5:** Sim — rebate estável, reputação forte

---

## 3. Pepperstone

### Identidade
- **Sede:** Melbourne, Austrália (fundado em 2010)
- **Entidades:** ASIC (Austrália), FCA (Reino Unido), CySEC (EU), DFSA (Dubai), SCB (Bahamas), BaFin (Alemanha)
- **Escala:** um dos brokers mais bem regulados do mundo; >400.000 clientes activos

### Tipos de conta
| Conta | Spread EURUSD (médio) | Comissão/lote (RT) | Depósito mínimo |
|---|---|---|---|
| Standard | 1.10 pips | $0 | $0 |
| Razor (MT4/MT5) | 0.10 pips | $7.00 ($3.50/lado) | $0 |

**Melhor para EAs:** Razor. Custo total EURUSD: $4.50/lote vs $11.00 na Standard.
**Depósito mínimo zero** — excepcionalmente acessível para iniciantes.

### Spreads reais medidos (Razor, Setembro 2025)
| Par | Spread médio | Comissão (RT) | Custo total |
|---|---|---|---|
| EURUSD | 0.10 pips | $7.00 | $4.50/lote |
| GBPUSD | 0.20 pips | $7.00 | $5.50/lote |
| USDCAD | 0.40 pips | $7.00 | $6.43/lote |
| XAUUSD | ~0.12–0.20 pips | $7.00 | ~$9.20/lote **(verificar)** |
| NAS100 | ~0.5–1.0 pontos | $7.00 | **(verificar)** |
| SPX500 | ~0.3 pontos | $7.00 | **(verificar)** |

### Modelo de execução
**ECN/STP** (A-book) — agrega liquidez de bancos Tier-1 e ECNs institucionais. Sem dealing desk. Sem requotes na conta Razor em condições normais.

### Latência e VPS
- **Servidor MT5:** Equinix NY4 (Nova Iorque) e LD4 (Londres)
- **VPS gratuito:** para traders activos (threshold por volume negociado)
- Parceria com BeeksFX para VPS de baixa latência

### GMT offset
- **GMT+2** (inverno) / **GMT+3** (verão/DST). Igual a IC Markets — NY close candles.

### Política sobre EAs
- Scalping: **permitido**
- News trading: **permitido** (sem bloqueio automático)
- HFT: **permitido**
- Hedging: **permitido**
- Stop level: **0 pips**

### Jurisdição / UE / Portugal
- Entidade CySEC para clientes UE/PT
- Leverage retail: **1:30** (ESMA)
- Leverage profissional: até **1:200**
- Swap-free disponível

### Plataformas
MT4, MT5, cTrader, TradingView (integrado), apps iOS/Android

### Depósitos e levantamentos
- Métodos: SEPA, cartão, PayPal, Skrill, Neteller, Apple Pay, Google Pay (adicionados 2025)
- Sem taxas de levantamento do lado Pepperstone
- Velocidade: e-wallets mesmo dia; SEPA 1-2 dias

### Swaps overnight
Competitivos; swap-free islâmico disponível.

### Reputação 2025/2026
- **Trustpilot:** 4.4/5 (~3.000+ reviews); ~81% 5 estrelas
- **ForexBrokers.com Trust Score:** 94/99 — um dos mais altos da indústria
- Pontos negativos: slippage reportado durante eventos de alta volatilidade; casos isolados de suporte lento

### Programa de afiliação / IB
- Rebate IB: ~$0.80/lote (Razor), ~0.32 pips (Standard)
- Plataforma de parceiros dedicada
- **Adequado para EApacksMT5:** Sim — depósito mínimo zero é ideal para iniciantes

---

## 4. Tickmill

### Identidade
- **Sede:** Seychelles / entidade regulada no Reino Unido e EU (fundado em 2014)
- **Entidades:** FCA (Reino Unido), CySEC (EU), FSA (Seychelles), FSCA (África do Sul), FSC (Labuan)
- **Escala:** broker de médio porte, bem reputado na comunidade algorítmica

### Tipos de conta
| Conta | Spread EURUSD (médio) | Comissão/lote (RT) | Depósito mínimo |
|---|---|---|---|
| Classic | 1.70 pips | $0 | $100 |
| Raw | 0.10 pips | $6.00 ($3.00/lado) | $100 |

**Melhor para EAs:** Raw. Custo total EURUSD: ~$7.00/lote — **um dos mais baixos do mercado**.

### Spreads reais medidos (Raw Account, Outubro 2025)
| Par | Spread médio | Comissão (RT) | Custo total |
|---|---|---|---|
| EURUSD | 0.10 pips | $6.00 | $7.00/lote |
| XAUUSD | ~0.09 pips | $6.00 | ~$6.90/lote **(verificar)** |
| NAS100 (USTEC) | ~1.93 pips | $6.00 | alto para scalping |
| SPX500 (US500) | ~0.39 pontos | $6.00 | competitivo |

**Nota:** Tickmill cobra $6 RT vs $7 RT da Pepperstone e IC Markets — vantagem de custo de 14%.

### Modelo de execução
**STP/ECN** — A-book confirmado. Velocidade de execução média: ~59ms. Freeze level mínimo.

### Latência e VPS
- **Servidor MT5:** Equinix LD4 (Londres) — relevante para traders europeus
- **VPS:** parcerias com fornecedores externos; descontos disponíveis para clientes
- Para clientes PT/UE: LD4 é mais próximo que NY4 — **vantagem latência sobre IC Markets/Pepperstone** para pares europeus

### GMT offset
- **GMT+2** (inverno) / **GMT+3** (verão) — igual aos outros brokers ECN

### Política sobre EAs
- Scalping: **permitido**
- News trading: **permitido**
- HFT: **permitido**
- Hedging: **permitido**
- VPS hosting para algo traders: disponível

### Jurisdição / UE / Portugal
- Entidade CySEC para UE/PT
- Leverage retail: **1:30** (ESMA)
- Clientes de Portugal aceites
- Swap-free disponível

### Plataformas
MT4, MT5, apps iOS/Android

### Depósitos e levantamentos
- Métodos: SEPA, cartão, Skrill, Neteller, transferência bancária
- Sem taxas de levantamento do lado Tickmill

### Reputação 2025/2026
- **Trustpilot:** 4.2/5 (~472 reviews)
- **ForexBrokers.com Trust Score:** 85/99
- **ForexPeaceArmy:** maioritariamente positivo; algumas queixas de demoras em suporte
- Ponto forte: spreads e comissões consistentemente baixos confirmados por traders reais

### Programa de afiliação / IB
- Programa IB com rebates por lote
- Menos conhecido que IC Markets/Pepperstone para promoção de packs
- **Adequado para EApacksMT5:** Sim (especialmente para utilizadores europeus que beneficiam do servidor LD4)

---

## 5. FP Markets

### Identidade
- **Sede:** Sydney, Austrália (fundado em 2005)
- **Entidades:** ASIC (Austrália), CySEC (EU), FSA (Seychelles), SVGFSA
- **Escala:** broker australiano estabelecido; mais de 10.000 reviews no Trustpilot

### Tipos de conta
| Conta | Spread EURUSD (médio) | Comissão/lote (RT) | Depósito mínimo |
|---|---|---|---|
| Standard | 1.1 pips | $0 | ~$100 AUD |
| Raw ECN | 0.0 pips (mínimo) | $6.00 (RT) | ~$100 AUD |

### Spreads reais (Raw ECN, 2025)
| Par | Spread médio | Comissão (RT) | Custo total |
|---|---|---|---|
| EURUSD | ~0.05–0.10 pips | $6.00 | ~$6.50/lote |
| XAUUSD | ~0.0 pips | $6.00 | ~$6.00/lote **(verificar)** |
| NAS100 | **(verificar)** | $6.00 | — |
| SPX500 | **(verificar)** | $6.00 | — |

### Modelo de execução
**ECN** (A-book). Regulação ASIC + CySEC reforça A-booking para clientes retail.

### Latência e VPS
- Servidores em NY4 e LD4
- VPS gratuito a partir de 5 lotes/mês
- Plataformas: MT4, MT5, **cTrader**, TradingView, Iress

### GMT offset
- **GMT+2** / **GMT+3** (DST) — padrão da indústria

### Política sobre EAs
- Scalping: **permitido**
- HFT: **permitido**
- News trading: **permitido**
- Stop level: 0 pips

### Jurisdição / UE / Portugal
- Entidade CySEC para UE/PT
- Leverage retail: **1:30** (ESMA)
- Clientes portugueses aceites

### Reputação 2025/2026
- **Trustpilot:** 5/5 (~10.094 reviews) — destaque positivo na indústria
- **ForexBrokers.com Trust Score:** 90/99
- Pontos positivos: excelente suporte ao cliente; spreads médios abaixo da média da indústria

### Programa de afiliação / IB
- CPA até $800 por cliente em regiões Tier-1
- Rebates ao nível Platinum: até $40/lote
- Prémio "Best Forex Partners Programme" Asia 2022
- **Adequado para EApacksMT5:** Sim — programa IB sólido

---

## 6. Eightcap

### Identidade
- **Sede:** Melbourne, Austrália (fundado em 2009)
- **Entidades:** ASIC, FCA, CySEC, SCB (Bahamas), VFSC (Vanuatu), FSCA
- **Escala:** broker de médio porte em crescimento; foco em plataformas modernas

### Tipos de conta
| Conta | Spread EURUSD (médio) | Comissão/lote (RT) | Depósito mínimo |
|---|---|---|---|
| Standard | 1.16 pips (Set 2025) | $0 | $100 |
| Raw | 0.10 pips | $7.00 ($3.50/lado) | $100 |

### Spreads reais (Raw, 2025)
| Par | Spread médio | Comissão (RT) | Custo total |
|---|---|---|---|
| EURUSD | 0.10 pips | $7.00 | $4.50/lote |
| XAUUSD | ~$0.12/micro lote | $7.00 | competitivo |
| NAS100 | **(verificar)** | $7.00 | — |
| SPX500 | **(verificar)** | $7.00 | — |

### Modelo de execução
ECN/STP. Latência média reportada: ~1ms via FXVM (parceiro VPS).

### Latência e VPS
- ProVPS disponível para contas Pro (UK FCA entity)
- Parceria com FXVM para baixa latência

### GMT offset
- **GMT+2** / **GMT+3** (DST)

### Política sobre EAs
- EAs suportados em MT5
- FlashTrader EA integrado (ferramenta proprietária de gestão de ordens)
- Scalping e HFT: **permitidos**

### Jurisdição / UE / Portugal
- Entidade CySEC para UE/PT
- **Nota:** sob entidade FCA (UK), só TradingView disponível; sob CySEC, MT5 + TradingView
- Clientes PT aceites via CySEC entity
- Leverage retail: **1:30**

### Reputação 2025/2026
- **Trustpilot:** 4.3/5 (~2.300+ reviews)
- **ForexBrokers.com:** Trust Score moderado
- Pontos positivos: spreads competitivos em EURUSD e XAUUSD; suporte responsivo
- Pontos negativos: alguns relatos de atrasos em levantamentos

### Programa de afiliação / IB
- Eightcap Partners: CPA, revenue share, account management dedicado
- Materiais de marketing multilíngues disponíveis
- **Adequado para EApacksMT5:** Possível; programa sólido mas menor notoriedade que IC Markets/Pepperstone

---

## 7. Exness

### Identidade
- **Sede:** Limassol, Chipre (fundado em 2008)
- **Entidades:** FCA (UK), CySEC (EU), FSA (Seychelles), CBCS, FSC (BVI), FSCA, CMA (Quénia)
- **Escala:** muito grande em mercados emergentes (Ásia, África, Médio Oriente); volume diário >$4 mil milhões

### AVISO IMPORTANTE — Clientes UE/Portugal
> **Exness NÃO aceita clientes de retalho da maioria dos países do EEE/UE** via a sua entidade CySEC regulada, que se foca em serviços B2B/institucional. Os clientes da UE que querem usar Exness são redirecionados para entidades offshore (FSA Seychelles, FSC BVI). Isto significa:
> - Sem protecção ESMA para investidores
> - Leverage pode ir até 1:2000 (mas sem protecção de saldo negativo garantida por regulação Tier-1)
> - **NÃO recomendado para clientes PT/UE** que procuram protecção regulatória adequada
> - **(verificar junto do broker se a política mudou em 2025/2026)**

### Tipos de conta
| Conta | Spread EURUSD | Comissão/lote (RT) | Depósito mínimo |
|---|---|---|---|
| Standard | variável | $0 | $10 |
| Raw Spread | 0.0 pips | $7.00 ($3.50/lado) | $200 |
| Zero | 0.0 pips (95% do tempo) | a partir de $0.40 ($0.20/lado) | $200 |
| Pro | baixo (sem comissão) | $0 | $1000 |

### Spreads reais (Raw Spread / Zero, 2025)
| Par | Spread médio | Comissão (RT) | Notas |
|---|---|---|---|
| EURUSD | 0.1–0.3 pips | $7.00 (Raw) | Competitivo |
| XAUUSD | 0.1–0.3 USD | $7.00 (Raw) | Entre os mais baixos |
| NAS100 | **(verificar)** | varia | — |
| SPX500 | **(verificar)** | varia | — |

### Modelo de execução
Misto — dependente da entidade. Offshore: possível B-book parcial. Não confirmado para entidade FCA/CySEC.

### Latência e VPS
- VPS gratuito integrado (para contas activas) — diferenciador positivo
- Servidores distribuídos globalmente

### GMT offset
- **GMT+2** / **GMT+3** (DST)

### Política sobre EAs
- Scalping, HFT, news trading: **permitidos** (entidades offshore; entidade EU — verificar)
- Sem restrições declaradas sobre estratégias

### Programa de afiliação / IB
- Programa Exness Affiliates: bem desenvolvido, popular em mercados emergentes
- Rebates por lote disponíveis
- **Adequado para EApacksMT5:** **Não recomendado** como broker principal para clientes PT/UE — risco regulatório

---

## 8. Vantage Markets

### Identidade
- **Sede:** Sydney, Austrália (fundado em 2009)
- **Entidades:** ASIC, FCA, CIMA (Ilhas Cayman), VFSC (Vanuatu), FSCA
- **Nota:** maioria dos clientes internacionais onboardados via VFSC (regulação fraca) — confirmar entidade para PT

### Tipos de conta
| Conta | Spread EURUSD (médio) | Comissão/lote (RT) | Depósito mínimo |
|---|---|---|---|
| Standard STP | ~1.1 pips | $0 | $50 |
| Standard Cent | ~1.1 pips | $0 | $50 |
| Raw ECN | 0.0 pips (mín.) | $6.00 ($3.00/lado) | $50 |
| Pro ECN | 0.0 pips (mín.) | $3.00 ($1.50/lado) | $10.000 |

**Melhor para EAs:** Raw ECN (custo total ~$6/lote) ou Pro ECN se volume alto.

### Spreads reais (Raw ECN, 2025)
| Par | Spread médio | Comissão (RT) | Notas |
|---|---|---|---|
| EURUSD | 0.0 pips (mín.) | $6.00 | Competitivo |
| XAUUSD | **(verificar)** | $6.00 | — |
| NAS100 | **(verificar)** | $6.00 | — |
| SPX500 | **(verificar)** | $6.00 | — |

### Modelo de execução
STP/ECN — 20+ fornecedores de liquidez Tier-1.

### Latência e VPS
- Sem inactividade fees
- VPS: parcerias externas (verificar)

### GMT offset
- **GMT+2** / **GMT+3** (DST)

### Política sobre EAs
- EAs em MT4 e MT5: **permitidos**
- Scalping: **permitido**

### Jurisdição / UE / Portugal
- **AVISO:** clientes PT provavelmente onboardados via VFSC (Vanuatu), não ASIC nem FCA
- Verificar entidade disponível para Portugal especificamente antes de recomendar
- Leverage via VFSC: até **1:1000** (sem protecção ESMA)

### Reputação 2025/2026
- **Trustpilot:** 4.5/5 (~9.000+ reviews) — muito positivo
- Leverage alta e boa execução mas risco regulatório para clientes EU
- Depósitos/levantamentos: sem taxa do lado broker; same-day reportado

### Programa de afiliação / IB
- 20.000+ parceiros activos; $5M em comissões mensais
- CPA até $1.200/cliente
- **Adequado para EApacksMT5:** Possível (programa IB atractivo) mas verificar entidade regulatória para PT

---

## 9. XM

### Identidade
- **Sede:** Limassol, Chipre (fundado em 2009)
- **Entidades:** CySEC (EU), ASIC, DFSA, IFSC (Belize) — entidade CySEC para EU/PT
- **Escala:** mais de 5 milhões de clientes; muito popular em mercados emergentes e Europa do Sul

### Tipos de conta
| Conta | Spread EURUSD (médio) | Comissão/lote (RT) | Depósito mínimo |
|---|---|---|---|
| Micro/Standard | 1.6 pips | $0 | $5 |
| Ultra Low | 0.8 pips | $0 | $50 |
| Zero | 0.1 pips | $7.00 ($3.50/lado) | $100 |

**Melhor para EAs:** Zero account — spreads de 0.0 pips com $7/lote RT.
**Depósito mínimo $5** — extremamente acessível para iniciantes.

### Spreads reais (Zero Account, 2025)
| Par | Spread médio | Comissão (RT) | Custo total |
|---|---|---|---|
| EURUSD | 0.1 pips | $7.00 | ~$4.50/lote |
| GBPUSD | **(verificar)** | $7.00 | — |
| XAUUSD | **(verificar)** | $7.00 | — |
| NAS100 | **(verificar)** | $7.00 | — |

### Modelo de execução
STP (Zero/Ultra Low) — sem dealing desk nas contas avançadas. Contas Micro/Standard podem ter B-book parcial.

### Latência e VPS
- Servidores em NY4 e LD4
- VPS disponível via parceiros
- GMT+2/GMT+3 (DST)

### Política sobre EAs
- Scalping: **permitido**
- Hedging: **permitido**
- EAs em MT4/MT5: **permitidos** em todas as contas
- News trading: **permitido**

### Jurisdição / UE / Portugal
- Entidade CySEC aceita clientes PT e restante UE
- Leverage retail: **1:30** (ESMA)
- **Bonus e promoções:** XM é muito agressivo em marketing de bónus; verificar elegibilidade para clientes EU (ESMA proíbe bónus para retail)
- Swap-free disponível

### Plataformas
MT4, MT5, WebTrader, apps iOS/Android

### Depósitos e levantamentos
- Métodos: cartão, transferência bancária, e-wallets
- Tempo de processamento: 24h declaradas; na prática 1-2 dias EU, até 7 dias outras regiões
- Primeiros levantamentos >$5.000 podem requerer verificação adicional
- **ForexPeaceArmy Trust Score:** 3.8/5 Trustpilot (~2.500 reviews)

### Reputação 2025/2026
- **Trustpilot:** 3.6–3.8/5 — misto; ~31% dão 1 estrela
- **ForexBrokers.com Trust Score:** 93/99 (regulação forte)
- Queixa recorrente: spreads aumentam em volatilidade; atrasos em levantamentos grandes
- Positivo: paga levantamentos há 15+ anos; suporte em muitos idiomas

### Programa de afiliação / IB
- CPA até $1.000/cliente; revenue share até $80/lote (forex/metais/crypto)
- Payouts diários; minimum $5
- Materiais em 25+ idiomas
- **Adequado para EApacksMT5:** Sim para iniciantes com depósito baixo; mas reputação Trustpilot abaixo dos top 3

---

## 10. Darwinex / Darwinex Zero

### Identidade
- **Sede:** Londres, Reino Unido (fundado em 2012)
- **Entidades:** FCA (UK), CNMV (Espanha)
- **Modelo único:** broker + exchange de estratégias (DARWIN index) — traders podem atrair capital de investidores

### Tipos de conta / Modelo
- **Darwinex (broker):** contas live para trading pessoal e gestão de capital
- **Darwinex Zero:** subscrição mensal (€38/mês) para trading com capital virtual → track record → atracção de capital até €375.000

### Spreads (ECN, 2025)
| Par | Spread (RAW/ECN) | Spread (Standard) | Comissão |
|---|---|---|---|
| EURUSD | ~0.1 pips | ~0.4 pips | presente na conta RAW |
| XAUUSD | **(verificar)** | **(verificar)** | — |

### Modelo de execução
ECN — A-book confirmado. Suporta MT4, MT5, ZeroMQ, Zorro, FIX API — o mais completo para algo traders avançados.

### Latência e VPS
- Servidores UK (LD4 / próximos)
- APIs para trading algorítmico avançado: diferenciador

### Política sobre EAs
- EAs: **plenamente suportados e incentivados** (o modelo de negócio baseia-se em traders algorítmicos)
- Scalping, HFT, news trading: **permitidos**
- Darwinex Zero trata automação e trading manual de forma **igual**

### Jurisdição / UE / Portugal
- FCA (UK) + CNMV (Espanha): regulação Tier-1 para europeus
- Pós-Brexit: clientes EU podem ser servidos via CNMV entity
- Clientes PT: verificar disponibilidade directa (FCA serve UK; CNMV serve mercado espanhol principalmente)
- Leverage: limitado conforme ESMA se via entidade EU

### Darwinex Zero — capital allocation
- Rating mínimo 75 → €30.000 garantidos
- Top performers: até **€375.000 em capital alocado**
- Taxa de performance: **15%** dos lucros
- Subscrição: **€38/mês**
- Ideal para traders que querem escalar sem capital próprio

### Reputação 2025/2026
- Reputação muito positiva na comunidade de trading algorítmico
- Nicho: traders sérios que querem atrair capital
- **Não adequado** para iniciantes que apenas querem correr EAs simples

### Programa de afiliação / IB
- Programa de afiliação existe mas menos agressivo em comissões vs XM/Vantage
- **Adequado para EApacksMT5:** Nicho específico — mencionar como opção avançada para traders que querem escalar capital com EAs, não como broker principal para iniciantes

---

## 11. RoboForex

### Identidade
- **Sede:** Belize (fundado em 2009)
- **Regulação principal:** FSC Belize (Tier-3 — fraca)
- **Nota:** sem entidade FCA, CySEC ou ASIC activa

### AVISO
> **RoboForex é regulado apenas por FSC Belize (Tier-3).** Sem protecção de investidor ao nível UE. Clientes PT/EU não têm garantias ESMA, sem fundo de compensação.

### Tipos de conta
| Conta | Spread EURUSD | Comissão/lote (RT) | Depósito mínimo |
|---|---|---|---|
| R StocksTrader | variável | variável | $10 |
| Prime ECN | 0.0 pips (mín.) | ~$4.00 ($2.00/lado) | $10 |
| ECN | 0.0 pips (mín.) | ~$4.00 ($2.00/lado) | $10 |

**Comissão $4 RT — mais baixa que IC Markets/Pepperstone ($7 RT).**

### Modelo de execução
ECN declarado. Sem confirmação independente de A-booking total.

### Política sobre EAs
- Suporta EAs, scalping, copy trading
- Popular em fóruns MQL5 como broker para teste de EAs

### Jurisdição / UE / Portugal
- **NÃO regulado por entidade EU reconhecida**
- Clientes PT a operar com RoboForex estão sob entidade Belize — sem protecção ESMA
- **Não recomendado para clientes PT/UE** em 2025/2026

### Reputação 2025/2026
- **Trustpilot:** misto (718 reviews)
- **Problemas reportados recorrentemente:**
  - Processos de verificação excessivos (KYC)
  - Levantamentos bloqueados em "security reviews" indefinidas
  - Bonus com condições de volume elevadas que bloqueiam levantamentos
  - Não é scam declarado mas regulação fraca cria risco elevado
- **ForexPeaceArmy:** queixas frequentes sobre levantamentos
- **Conclusão:** alto risco para capital real, especialmente sem regulação Tier-1

---

## 12. Outros brokers relevantes em 2025/2026

### BlackBull Markets
- **Sede:** Nova Zelândia; regulado por FMA (NZ), FSA (Seychelles)
- Spreads competitivos, MT5 suportado, ECN
- Spread EURUSD: 0.0 pips (Zero account), comissão $6 RT
- **Para PT/EU:** disponível mas sem entidade CySEC/FCA directa — verificar
- Programa IB via BlackBull Partners — bem desenvolvido

### Moneta Markets
- **Sede:** Vanuatu/UK; regulado por VFSC, FCA
- Velocidade de execução MT5 destacada como das mais rápidas da indústria
- Adequado para EAs de velocidade; verificar entidade para EU

### OANDA
- **Sede:** USA; regulado por NFA/CFTC, FCA, IIROC
- Muito sólido mas mais vocacionado para retail manual; spreads menos competitivos para EAs
- Spread EURUSD standard: ~1.2 pips

### Alpari
- **Sede:** St. Vincent and Grenadines; regulação fraca
- Pro ECN: $5 RT comissão; spreads competitivos
- **Não recomendado** para PT/EU — regulação offshore

### StarTrader / ThinkMarkets
- ECN com spreads a partir de 0.0 pips
- Regulação verificar caso a caso para UE

---

## 13. Tabela-resumo comparativa

| Broker | EURUSD (Raw, médio) | Comissão RT | Aceita UE/PT | MT5 | Política EA | Trustpilot | VPS recom. | Recom. EApacksMT5 |
|---|---|---|---|---|---|---|---|---|
| **IC Markets** | 0.10 pips | $7.00 | Sim (CySEC) | Sim | Permissivo | 4.8/5 | NY4 | **TOP 1** |
| **Pepperstone** | 0.10 pips | $7.00 | Sim (CySEC) | Sim | Permissivo | 4.4/5 | NY4/LD4 | **TOP 2** |
| **Tickmill** | 0.10 pips | $6.00 | Sim (CySEC) | Sim | Permissivo | 4.2/5 | LD4 | **TOP 3** |
| FP Markets | ~0.05 pips | $6.00 | Sim (CySEC) | Sim | Permissivo | 5/5 | NY4/LD4 | Alternativa forte |
| Eightcap | 0.10 pips | $7.00 | Sim (CySEC) | Sim | Permissivo | 4.3/5 | NY4 | Alternativa |
| XM | 0.10 pips (Zero) | $7.00 | Sim (CySEC) | Sim | Permissivo | 3.8/5 | NY4/LD4 | Iniciantes depósito baixo |
| Vantage | 0.0 pips (mín.) | $6.00 | Sim* (verificar entidade) | Sim | Permissivo | 4.5/5 | — | Com ressalva |
| Exness | 0.1–0.3 pips | $7.00 (Raw) | Não (retail EU) | Sim | Permissivo | — | — | Não recomendado EU/PT |
| Darwinex | ~0.1 pips | presente | Sim (FCA/CNMV) | Sim | Incentivado | — | LD4 | Avançados |
| RoboForex | ~0.0 pips | $4.00 | Não (FSC Belize) | Sim | Permissivo | misto | — | Não recomendado |

*Vantage: verificar se entidade disponível para PT é FCA/ASIC ou VFSC.

---

## 14. Spreads por par-chave — tabela detalhada

### Contas Raw/ECN (custo total = spread + comissão, em pips equivalentes para $100k lote)

| Par | IC Markets Raw | Pepperstone Razor | Tickmill Raw | FP Markets Raw | Eightcap Raw |
|---|---|---|---|---|---|
| EURUSD | 0.10 + $7 | 0.10 + $7 | 0.10 + $6 | ~0.05 + $6 | 0.10 + $7 |
| GBPUSD | 0.23 + $7 | 0.20 + $7 | **(verificar)** | **(verificar)** | **(verificar)** |
| USDCAD | 0.25 + $7 | 0.40 + $7 | **(verificar)** | **(verificar)** | **(verificar)** |
| XAUUSD | ~0.10 + $7 | ~0.12 + $7 | ~0.09 + $6 | ~0.0 + $6 | ~0.12 + $7 |
| NAS100 | ~0.5–1.0 pt + $7 | ~0.5–1.0 pt + $7 | ~1.93 pt + $6 | **(verificar)** | **(verificar)** |
| SPX500 | ~0.3–0.5 pt + $7 | ~0.3 pt + $7 | ~0.39 pt + $6 | **(verificar)** | **(verificar)** |

**Notas:**
- NAS100 nos brokers ECN tem spread mais elevado que forex (liquidez diferente)
- Para scalping de NAS100 comparar spread efectivo + comissão com cuidado
- Fontes: Myfxbook, TradersUnion, bestbrokers.com, sites oficiais (Set-Out 2025)

---

## 15. TOP 3 para o EApacksMT5

### Critérios de selecção
1. Aceita iniciantes UE/PT com depósito €200-€1000
2. MT5 fácil de instalar e configurar
3. Spreads competitivos nos pares dos packs (XAUUSD, EURUSD, USDCAD, SPX500, NAS100)
4. Sem restrições a EAs / setfiles padrão
5. Programa de afiliação utilizável com rebates por lote
6. Reputação sólida e Trustpilot >4.0

---

### TOP 1 — IC Markets

**Por que razão:**
- Trustpilot 4.8/5 (46.000 reviews) — a reputação mais sólida da lista
- Entidade CySEC confirmada para clientes PT/UE; leverage 1:30 conforme ESMA
- Raw Spread MT5: EURUSD 0.10 pips + $7 RT → custo total entre os mais baixos
- XAUUSD e NAS100 competitivos (confirmar com dados Myfxbook actuais)
- Stop level = 0 pips → compatível com qualquer EA, incluindo scalpers de ouro
- Servidor NY4: latência sub-1ms com VPS adequado
- GMT+2/GMT+3: padrão NY close → indicadores baseados em sessões funcionam correctamente por defeito
- Programa IB com rebate $1.60/lote (Raw Spread)
- Depósito mínimo $200 (acessível para iniciantes europeus)

**Ponto de atenção:** comissão $7 RT ligeiramente acima de Tickmill ($6 RT) — diferença de $1/lote.

---

### TOP 2 — Pepperstone

**Por que razão:**
- **Depósito mínimo $0** — o mais acessível para iniciantes absolutos
- Trust Score ForexBrokers.com: 94/99 — o mais alto da lista
- Trustpilot 4.4/5 com ~81% de 5 estrelas
- Razor: EURUSD 0.10 pips + $7 RT; GBPUSD 0.20 pips + $7 RT
- FCA + CySEC + ASIC — regulação tripla Tier-1
- SEPA disponível + Apple Pay/Google Pay (adicionados 2025) → fácil depósito para europeus
- GMT+2/GMT+3: NY close candles padrão
- Suporte: bem avaliado; sem requotes declaradas
- Programa IB: rebate $0.80/lote (Razor); plataforma de parceiros funcional

**Ponto de atenção:** comissão $7 RT igual a IC Markets; ligeiramente mais cara que Tickmill.

---

### TOP 3 — Tickmill

**Por que razão:**
- **Comissão mais baixa**: $6 RT vs $7 RT IC Markets/Pepperstone → poupa $1/lote = 14% de redução de custos em estratégias de volume
- EURUSD Raw: 0.10 pips + $6 → custo total $7/lote
- XAUUSD: ~0.09 pips + $6 → **um dos mais baratos para ouro**
- Servidor LD4 (Londres): **vantagem de latência para clientes europeus** sobre brokers com servidor NY4
- CySEC + FCA → regulação Tier-1, aceita PT/UE
- Trust Score 85/99 (ForexBrokers.com); Trustpilot 4.2/5
- Depósito mínimo: $100
- Stop level mínimo → compatível com EAs de scalping

**Ponto de atenção:** menor notoriedade que IC Markets/Pepperstone junto de iniciantes — pode requerer mais explicação no marketing dos packs.

---

### Como apresentar ao cliente do EApacksMT5

```
Para iniciantes EU/PT com €200-€1000:
  → Pepperstone Razor (depósito mínimo €0, fácil de abrir)
  → IC Markets Raw Spread (reputação #1, spreads excelentes)

Para traders mais activos ou com foco em custos:
  → Tickmill Raw (comissão mais baixa, servidor europeu LD4)

Para pack focado em XAUUSD:
  → Tickmill Raw (XAUUSD 0.09 pips + $6) OU IC Markets Raw (~0.10 + $7)
```

---

## 16. Brokers a EVITAR em 2025/2026

### Evitar para clientes UE/PT

| Broker | Razão |
|---|---|
| **RoboForex** | Regulação apenas FSC Belize (Tier-3); levantamentos problemáticos reportados frequentemente; sem protecção ESMA |
| **Exness** (retail EU) | Não onboarda clientes EU/PT via entidade regulada Tier-1; offshore por defeito para europeus |
| **Alpari** | Entidade principal em St. Vincent (offshore); sem regulação EU activa |
| **FXC Markets** | Scam documentado; sem regulação legítima; problemas graves de levantamento |
| **HQBroker** | Não licenciado; manipulação de contas documentada |
| **Brokerz** | Não regulado; proibido em várias regiões; levantamentos congelados |
| **Olsson Capital** | Clone broker; informação enganosa; fundos congelados |

### Sinais de alerta gerais (2025)
- Brokers que oferecem alavancagem >1:30 a clientes retail da UE (viola ESMA)
- Ausência de regulação Tier-1 (CySEC, FCA, ASIC, BaFin)
- Promessas de lucros garantidos com EAs
- Processos de levantamento que exigem "mais trading" para desbloquear fundos
- Demos que mostram spreads muito inferiores às contas live
- Entidade regulatória = FSC Belize, IFSC Belize, FSA Vanuatu como única regulação

### Brokers com reputação a monitorizar
- **XM:** reputação mista (Trustpilot 3.8); spreads podem alargar em volatilidade; pagam mas com atrasos frequentes em levantamentos grandes
- **Vantage Markets:** programa IB atractivo mas verificar se cliente PT é onboardado via VFSC (Vanuatu) em vez de ASIC/FCA

---

## 17. Demo accounts — realismo vs ficção

### Brokers com demo realista (condições próximas do live)
| Broker | Qualidade da Demo |
|---|---|
| **IC Markets** | Alta — spreads e execução próximos do live; liquidez agregada de verdade |
| **Pepperstone** | Alta — ECN real reflectido na demo Razor |
| **FP Markets** | Alta — demo cTrader especialmente fiel ao live |

### Brokers onde a demo pode iludir
| Broker | Problema |
|---|---|
| **Tickmill** | Demo não sujeita a requotes ou slippage → live pode ter slippage em high-impact news |
| **XM** | Demo com spreads mais apertados que live em períodos voláteis |
| **RoboForex** | Demo pode mostrar execução ideal que não reflecte entidade offshore real |

### Recomendação para clientes EApacksMT5
> Sempre testar o EA num **live account com lote mínimo (0.01)** antes de escalar. O backtesting em demo/histórico não captura slippage real, spread widening em notícias, nem latência da VPS.

---

## 18. GMT offset, VPS e latência por broker

### GMT offset do servidor MT5

| Broker | GMT Inverno | GMT Verão (DST USA) | Nota |
|---|---|---|---|
| IC Markets | GMT+2 | GMT+3 | Ajuste automático Março/Novembro |
| Pepperstone | GMT+2 | GMT+3 | Ajuste automático |
| Tickmill | GMT+2 | GMT+3 | Standard |
| FP Markets | GMT+2 | GMT+3 | Standard |
| Eightcap | GMT+2 | GMT+3 | Standard |
| XM | GMT+2 | GMT+3 | Standard |
| Exness | GMT+2 | GMT+3 | Standard |
| RoboForex | GMT+2 | GMT+3 | Standard |

**Nota crítica para EAs:** a maioria dos EAs e setfiles distribuídos em fóruns e no MQL5 Market assumem GMT+2 (inverno) / GMT+3 (verão) — o padrão NY close. Brokers fora deste padrão (e.g. GMT+0 ou GMT+1) **quebram indicadores de sessão** (Asian session, London open) e EAs baseados em horas fixas. Todos os brokers desta lista seguem o padrão correcto.

### Servidores e VPS recomendado

| Broker | Servidor principal | Segundo servidor | VPS recomendado (baixa latência) |
|---|---|---|---|
| IC Markets | Equinix NY4 (Nova Iorque) | — | BeeksFX NY4, FXVM NY4, Contabo NY4 |
| Pepperstone | Equinix NY4 | Equinix LD4 | BeeksFX NY4 ou LD4 |
| Tickmill | Equinix LD4 (Londres) | — | BeeksFX LD4, Vultr London, OVHcloud UK |
| FP Markets | NY4 + LD4 | — | BeeksFX NY4 ou LD4 |
| Eightcap | NY4 | — | FXVM NY4, BeeksFX NY4 |
| XM | NY4 + LD4 | — | BeeksFX NY4 |

### Latência esperada
- **VPS no mesmo datacenter do broker:** 0.1–1ms (ideal para scalping de alta frequência)
- **VPS em datacenter diferente (mesmo país):** 3–10ms (aceitável para EAs de médio prazo)
- **VPS em continente diferente:** 80–150ms (inaceitável para scalping)

### Providers VPS recomendados para EAs MT5
| Provider | Datacenter | Latência NY4 | Latência LD4 | Preço/mês |
|---|---|---|---|---|
| **BeeksFX** | NY4 + LD4 + TY3 | 0.8ms | 0.8ms | $25–$50 |
| **FXVM** | NY4 + LD4 | 1–2ms | 1–2ms | $25–$40 |
| **ForexVPS.net** | NY4 | sub-1ms | — | $20–$35 |
| **OVHcloud** | LD4 / Frankfurt | 3–4ms | 3–4ms | €10–€20 |
| **Contabo** | Frankfurt / NY | variável | 5–8ms | €5–€15 |

**Nota:** Contabo é mais barato mas latência menos consistente. BeeksFX é premium mas o mais rápido para brokers no Equinix.

---

## 19. Execução de EAs — particularidades técnicas

### Stop Level (distância mínima de ordens ao preço de mercado)

| Broker | Stop Level | Impacto em EAs |
|---|---|---|
| IC Markets | **0 pips** | Nenhuma restrição; EAs podem abrir SL/TP muito próximos |
| Pepperstone | **0 pips** | Ideal para scalpers |
| Tickmill | **0 pips** (verificar) | Sem restrição declarada |
| FP Markets | **0 pips** | Sem restrição |
| XM | variável | Verificar por instrumento |

> EAs com SL/TP muito curtos (e.g. 1-3 pips) podem falhar em brokers com stop level >0.

### Tick precision / Volume mínimo
- Todos os brokers da lista suportam micro lotes (0.01 lot = 1.000 unidades)
- IC Markets, Pepperstone, Tickmill: tick size standard conforme MT5

### Slippage típico (reportado pela comunidade, 2025)
| Broker | Slippage Médio | Em High-Impact News |
|---|---|---|
| IC Markets Raw | ~0.1–0.5 pips | Pode aumentar para 1–3 pips |
| Pepperstone Razor | ~0.1–0.5 pips | Pode aumentar para 1–3 pips |
| Tickmill Raw | ~0.1 pips (~59ms exec) | Moderado |
| XM Standard | maior que Raw/ECN | Pode ser significativo |

### Considerações para setfiles dos packs
1. **GMT offset:** confirmar que o EA usa GMT+2/GMT+3 — padrão correcto para todos os brokers desta lista
2. **Stop level:** usar stop level mínimo ≥ 0 no setfile para IC Markets/Pepperstone/Tickmill
3. **Spread máximo no setfile:** calibrar com spreads reais da conta Raw (não da Standard)
4. **Volume mínimo:** 0.01 lote suportado em todos
5. **News filter:** se o EA tem filtro de notícias, assegurar que o horário está em GMT e não hora local

---

## 20. Programa de afiliação / IB — sumário

| Broker | Modelo | Comissão máxima | Plataforma IB | Pagamentos |
|---|---|---|---|---|
| **IC Markets** | Revenue share / rebate | ~$1.60/lote (Raw) | icmarketspartners.com | Regular |
| **Pepperstone** | Revenue share / CPA | ~$0.80/lote (Razor) | partners.pepperstone.com | Regular |
| **FP Markets** | CPA + rebate | CPA $800 (Tier-1); $40/lote (Platinum) | fpmarkets.com/partners | Regular |
| **XM** | CPA + revenue share | CPA $1.000; $80/lote forex | xm.com/partners | Diário, min $5 |
| **Vantage** | CPA + IB rebate | CPA $1.200; $5M mensais total | vantagemarkets.com/partners | — |
| **Eightcap** | CPA + revenue share | — | eightcap.com/partners | — |
| **Tickmill** | IB rebate | por lote | tickmill.com/partners | — |

### Recomendação para EApacksMT5
Para um modelo de negócio de venda de packs + recomendação de broker:

1. **IC Markets** — programa IB estabelecido, rebate consistente, broker com melhor Trustpilot → conversão elevada
2. **FP Markets** — CPA mais alto ($800) e prémio de IB programme; útil se foco em Tier-1 geografias
3. **XM** — maior escala de afiliação, CPA $1.000 e payout diário; útil se foco em volume de clientes com depósito baixo

---

## Fontes principais consultadas

- https://www.forexbrokers.com/guides/metatrader-5-brokers
- https://www.bestbrokers.com/reviews/ic-markets/spreads-fees-and-commissions/
- https://www.bestbrokers.com/reviews/pepperstone/spreads-fees-and-commissions/
- https://www.bestbrokers.com/reviews/eightcap/
- https://www.icmarkets.com/global/en/trading-accounts/raw-spread-account
- https://www.forexbrokers.com/reviews/tickmill
- https://tradersunion.com/brokers/forex/view/tickmill/fees-and-spread/
- https://www.daytrading.com/tickmill
- https://www.daytrading.com/xm
- https://www.daytrading.com/vantage
- https://tradersunion.com/brokers/forex/view/darwinex-zero/
- https://propfirmupdate.com/reviews/darwinex-zero
- https://broker-panel.com/companies/roboforex-review-2025-regulation-risks-withdrawals-real-issues/
- https://www.forexpeacearmy.com/ (reviews IC Markets, Tickmill, XM, RoboForex)
- https://www.trustpilot.com (IC Markets, Pepperstone, Tickmill, FP Markets, Eightcap, Vantage, XM)
- https://www.myfxbook.com/forex-broker-spreads/ (IC Markets, Pepperstone, FP Markets)
- https://www.icmarkets.com/blog/us-daylight-savings-server-time-changing-to-gmt3-2025/
- https://www.vpsforextrader.com/blog/forex-vps-location/
- https://www.quantvps.com/blog/vps-forex
- https://icmarketrebate.com/en/
- https://www.pipsbackfx.com/forex-brokers/ic-markets-rebate/
- https://tradingfinder.com/brokers/pepperstone/rebate/
- https://www.compareforexbrokers.com/reviews/pepperstone-vs-ic-markets/
- https://fxscouts.com/forex-brokers/demo-accounts/

---

*Documento gerado: Maio 2026. Spreads e comissões são dinâmicos — verificar directamente no site do broker antes de publicar materiais de marketing. Campos marcados com (verificar) requerem confirmação em Myfxbook ou no site oficial antes de usar em documentação de vendas.*

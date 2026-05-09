# Axi Select → StrategyQuant X Tool (v2)

## O que é

Ferramenta profissional que lê o **Product Schedule MT4/MT5** da broker **Axi Select** (PDF) e extrai as especificações de cada instrumento já formatadas para os campos do **StrategyQuant X → Add Instrument**.

### Por que v2?

A v1 tinha um erro crítico no campo **Point value in $**: usava o contract size cru (ex: 100.000) para todos os pares, o que está correto apenas quando a **moeda de cotação é USD** (EURUSD, GBPUSD, etc.).

Para pares como **EURAUD**, **USDJPY**, **GBPJPY**, **USDCAD**, o valor do pip é calculado na moeda de cotação (AUD, JPY, CAD, etc.) e precisa de ser **convertido para USD** antes de ser inserido no SQX.

A v2 faz esta conversão automaticamente usando taxas de câmbio actualizáveis.

---

## Ficheiros

| Ficheiro | Descrição |
|----------|-----------|
| `axi_sqx_tool_v2.py` | Script principal (v2) |
| `product-schedule.pdf` | PDF da AxiTrader LLC |
| `exchange_rates.json` | Taxas de câmbio cache (auto-gerado) |
| `axi_select_sqx_instruments.csv` | Export CSV (auto-gerado) |
| `axi_select_sqx_instruments.json` | Export JSON (auto-gerado) |
| `axi_select_sqx_preset.txt` | Preset de símbolos (auto-gerado) |
| `README-SQX-TOOL-v2.md` | Esta documentação |

---

## Instalação

```bash
cd /Users/cesaralmeida/Desktop/Progetos/agente-trade
python3 -m venv .venv
source .venv/bin/activate
pip install pymupdf
```

---

## Uso

### Consultar um símbolo

```bash
python3 axi_sqx_tool_v2.py EURUSD
python3 axi_sqx_tool_v2.py EURAUD
python3 axi_sqx_tool_v2.py XAUUSD
python3 axi_sqx_tool_v2.py NAS100.fs
```

### Múltiplos símbolos de uma vez

```bash
python3 axi_sqx_tool_v2.py EURUSD XAUUSD NAS100.fs GBPJPY
```

### Listar todos (119+ instrumentos)

```bash
python3 axi_sqx_tool_v2.py --list
```

### Pesquisa parcial

```bash
python3 axi_sqx_tool_v2.py --search XAU
python3 axi_sqx_tool_v2.py --search JPY
```

### Exportar CSV

```bash
python3 axi_sqx_tool_v2.py --csv
```

### Exportar JSON

```bash
python3 axi_sqx_tool_v2.py --json
```

### Criar preset com símbolos específicos

```bash
python3 axi_sqx_tool_v2.py --preset EURUSD XAUUSD NAS100.fs EURAUD USDCAD
```

Gera `axi_select_sqx_preset.txt` pronto a copiar.

---

## Taxas de câmbio

### Ver taxas em uso

```bash
python3 axi_sqx_tool_v2.py --rates
```

### Actualizar taxas via API (gratuito)

```bash
python3 axi_sqx_tool_v2.py --update-rates
```

Busca taxas actualizadas de `exchangerate-api.com` e guarda em `exchange_rates.json`.

### Taxas default (se não houver internet)

| Moeda | Taxa → USD |
|-------|-----------|
| EUR | 1.1200 |
| GBP | 1.3000 |
| AUD | 0.6500 |
| CAD | 0.7300 |
| CHF | 1.1800 |
| JPY | 0.0067 |
| NZD | 0.6000 |
| ... | ... |

> **Nota:** As taxas fluctuam. Para backtests mais precisos, actualiza pelo menos uma vez por mês (conforme recomendado no fórum do SQ).

---

## Regra do Point Value (documentação oficial)

### Fórmula

```
Point Value = Contract Size × Taxa(Quote Currency → USD)
```

### Como o SQX calcula

```
Valor monetário do pip = Point Value × Pip/Tick size
```

### Exemplos

| Par | Quote | Contract Size | Taxa | **Point Value** | Valor real do pip |
|-----|-------|---------------|------|-----------------|-------------------|
| EURUSD | USD | 100.000 | 1.00 | **100000** | $10.00 |
| EURAUD | AUD | 100.000 | 0.65 | **65000** | $6.50 |
| USDJPY | JPY | 100.000 | 0.0067 | **670** | $6.70 |
| USDCAD | CAD | 100.000 | 0.73 | **73000** | $7.30 |
| GBPJPY | JPY | 100.000 | 0.0067 | **670** | $6.70 |
| EURGBP | GBP | 100.000 | 1.30 | **130000** | $13.00 |
| XAUUSD | USD | 100 oz | 1.00 | **100** | $1.00 |
| NAS100.fs | USD | 20x | 1.00 | **20** | $20.00 |

### Cálculo manual (para verificação)

```
EURAUD:
  1 pip = 0.0001
  Contract size = 100.000 EUR
  Value per pip = 100.000 × 0.0001 = 10 AUD
  Taxa AUD/USD = 0.65
  Point Value = 100.000 × 0.65 = 65.000
  Valor em USD = 65.000 × 0.0001 = $6.50 ✓
```

---

## Instrumentos suportados (119+)

### Forex Standard (61 pares)
EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, EURJPY, GBPJPY, EURGBP, USDCHF, EURAUD, ...

### Mini FX
EURUSD.min, GBPUSD.min, USDJPY.min, XAUUSD.min

### Bullion Spot
XAUUSD, XAGUSD, XAUEUR, XAUGBP, XAUAUD, XAUCHF, XPTUSD

### Index Cash
USTECH (NAS100), US30, US500, GER40, UK100, AUS200, JPN225, EU50, FRA40, ...

### Index Futures
NAS100.fs, DJ30.fs, S&P.fs, DAX40.fs, FT100.fs

### Commodity Cash
USOIL, UKOIL

### Commodity Futures
WTI.fs, BRENT.fs

### Crypto
BTCUSD, ETHUSD, XRPUSD, ADAUSD, DOTUSD, etc.

---

## Campos do StrategyQuant X

| Campo SQX | Como é calculado |
|-----------|-----------------|
| **Instrument** | Symbol do PDF |
| **Data type** | Forex → `Forex`, Bullion/Index/Comm → `CFD`, Futures → `Futures` |
| **Pip/Tick size** | Forex 5 dec = `0.0001`, JPY = `0.01`, Gold = `1.00`, Silver = `0.1` |
| **Pip/Tick step** | Forex = `0.00001`, JPY = `0.001`, Gold/Silver = `0.01` |
| **Point value in $** | `Contract Size × Taxa(Quote→USD)` — **convertido!** |
| **Default spread** | Estimativa realista (EURUSD=1.0, XAUUSD=35, etc.) |
| **Default slippage** | Forex = `1`, outros = `2` |
| **Order size mult.** | Min trade size do PDF |
| **Order size step** | Min trade size do PDF |
| **Commissions** | Standard = `None`; Premium/Elite = mudar para `Per trade` |
| **Triple swap** | Dia do PDF (Wednesday/Thursday/Friday) |
| **Rollout hour** | `23:00` (horário MT4 server) |

---

## Dicas para backtest realista

1. **Cria um Broker Profile "Axi Select"** no SQX e usa-o em todos os projetos
2. **Actualiza as taxas** pelo menos uma vez por mês: `python3 axi_sqx_tool_v2.py --update-rates`
3. **Para contas Premium/Elite**, muda commissions para `Per trade`:
   - USD account: `$4.50` per standard contract (round-turn = $9.00)
4. **Para Gold (XAUUSD)**, o spread na Axi varia entre 15-50 pips. O valor `35` é conservador.
5. **Timezone**: Servidor MT4 da Axi é GMT+2 (EST) / GMT+3 (DST). Configura o QuantDataManager com este timezone.

---

## Fontes consultadas

- [StrategyQuant Forum: Don't forget the point value!](https://strategyquant.com/forum/topic/3214-how-to-dont-forget-the-point-value/)
- [StrategyQuant Forum: Point value in $](https://strategyquant.com/forum/topic/5772-point-value-in/)
- [QuantMonitor: Setting Point Value for CFDs](https://quantmonitor.net/setting-point-value-tick-pip-step-size-for-cfds/)
- [NoNonsenseTrader: Mastering Data Configuration](https://nononsensetrader.com/chapter-2-the-bedrock-mastering-data-configuration-in-strategyquant/)
- [StrategyQuant Docs: Broker Profiles](https://strategyquant.com/doc/strategyquant/broker-profiles/)

---

## Manutenção

Se a Axi actualizar o `product-schedule.pdf`, substitui o ficheiro e corre:
```bash
python3 axi_sqx_tool_v2.py --csv
```

Se as taxas de câmbio mudarem significativamente:
```bash
python3 axi_sqx_tool_v2.py --update-rates
```

---

## Histórico de versões

| Versão | Data | Mudanças |
|--------|------|----------|
| v1 | 2026-05-09 | Parser básico do PDF |
| **v2** | **2026-05-09** | **Conversão automática de Point Value para USD; taxas de câmbio actualizáveis; exportação CSV/JSON/Preset; 119+ instrumentos** |

# Ferramenta Axi Select → StrategyQuant X

## O que é

Script Python que lê o **Product Schedule MT4/MT5** da broker **Axi Select** (PDF) e extrai as especificações de cada instrumento já formatadas para os campos do **StrategyQuant X → Add Instrument**.

## Problema que resolve

No StrategyQuant X, quando adicionas um instrumento manualmente, tens de preencher ~15 campos (Pip/Tick size, Point value, Spread, Slippage, Order size, Swap, etc.). Este script faz o trabalho de ler o PDF oficial da Axi e devolve os valores prontos a copiar.

## Ficheiros

| Ficheiro | Descrição |
|----------|-----------|
| `axi_sqx_instrument_tool.py` | Script principal |
| `product-schedule.pdf` | PDF da AxiTrader LLC (Product Schedule MT4/MT5) |
| `README-SQX-TOOL.md` | Este ficheiro |

## Instalação

```bash
cd /Users/cesaralmeida/Desktop/Progetos/agente-trade
python3 -m venv .venv
source .venv/bin/activate
pip install pymupdf
```

## Uso

### 1. Consultar um símbolo

```bash
python3 axi_sqx_instrument_tool.py EURUSD
```

Output exemplo (campos do SQX já preenchidos):
```
  Broker profile........................ Axi Select
  Instrument............................ EURUSD
  Data type............................. Forex
  Description........................... Euro vs US Dollar
  Pip/Tick size......................... 0.0001
  Pip/Tick step......................... 0.00001
  Point value in $...................... 1
  Default spread * pips................. 1.0
  Default slippage * pips............... 1
  ...
```

### 2. Listar todos os símbolos disponíveis

```bash
python3 axi_sqx_instrument_tool.py --list
```

### 3. Pesquisa parcial

```bash
python3 axi_sqx_instrument_tool.py --search XAU
```

### 4. Exportar para JSON

```bash
python3 axi_sqx_instrument_tool.py --json EURUSD
```

## Instrumentos suportados (73+)

- **Forex Standard**: EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, EURJPY, GBPJPY, EURGBP, USDCHF, etc.
- **Mini FX**: EURUSD.min, GBPUSD.min, USDJPY.min, XAUUSD.min
- **Bullion Spot**: XAUUSD, XAGUSD, XAUEUR, XAUGBP, XAUAUD, XAUCHF, XPTUSD
- **Index Cash**: NAS100, US30, US500, GER40, UK100, AUS200, JPN225
- **Index Futures**: NAS100.fs, DJ30.fs, S&P.fs, DAX40.fs, FT100.fs
- **Commodity Cash**: USOIL, UKOIL
- **Commodity Futures**: WTI.fs, BRENT.fs
- **Crypto**: BTCUSD, ETHUSD, XRPUSD, ADAUSD, etc.

## Mapeamento de campos StrategyQuant X

| Campo SQX | Fonte no PDF | Notas |
|-----------|-------------|-------|
| **Instrument** | Symbol | Ex: `EURUSD` |
| **Data type** | Categoria | Forex → `Forex`, Bullion/Index/Comm → `CFD`, Futures → `Futures` |
| **Pip/Tick size** | Calculado | Forex 5 decimais = `0.0001`, JPY = `0.01`, Gold = `1.00`, Silver = `0.1` |
| **Pip/Tick step** | Calculado | Forex = `0.00001`, JPY = `0.001`, Gold/Silver = `0.01` |
| **Point value in $** | Contract Size | Forex standard = `1`, mini = `0.1`, XAU = `1`, XAG = `50` |
| **Default spread** | Estimativa realista | EURUSD = `1.0`, XAUUSD = `35`, etc. |
| **Default slippage** | Estimativa | Forex = `1`, outros = `2` |
| **Order size multiplier** | Min Trade Size | Ex: `0.01` (micro lot) |
| **Order size step** | Min Trade Size | Ex: `0.01` |
| **Commissions model** | Account type | Standard = `None`; Premium/Elite = mudar para `Per trade` |
| **Triple swap on** | 3 Day Financing | Wednesday, Thursday ou Friday |
| **Rollout hour** | Fixo | `23:00` (horário MT4 server GMT+2/+3) |

## Valores que NÃO estão no PDF

- **Swap Long/Short ($/day)**: O PDF não publica taxas de swap. Deixa em `0` no backtest inicial ou consulta o MT5 da Axi (clica com botão direito no símbolo → Specification → Swap long / Swap short).
- **Spread real**: O PDF diz que contas Standard têm spread embutido. Os valores no script são estimativas conservadoras para backtest. Ajusta conforme observares na plataforma real.

## Dicas para backtest realista no SQX

1. **Cria um Broker Profile chamado "Axi Select"** no StrategyQuant X e usa-o em todos os projetos.
2. **Para contas Premium/Elite**, muda o commissions model para `Per trade` e coloca:
   - USD account: `$4.50` per standard contract (round-turn = `$9.00` por lot, mas o SQX calcula metade na entrada e metade na saída — experimenta `$4.50` ou `$9.00` e verifica o resultado no backtest).
3. **Para Gold (XAUUSD)**, o spread na Axi pode variar entre 15-50 pips dependendo da sessão. O valor `35` é conservador para backtest.
4. **Timezone**: O servidor MT4 da Axi é GMT+2 (EST) / GMT+3 (DST). Configura o QuantDataManager com este timezone.

## Como adicionar um instrumento no StrategyQuant X

1. Abre o **StrategyQuant X**
2. Vai a **Data → Add Instrument**
3. Seleciona ou cria o **Broker profile: Axi Select**
4. Preenche cada campo com os valores que o script devolve
5. Clica **Save**
6. Repete para cada símbolo que vais usar (EURUSD, XAUUSD, etc.)

## Manutenção

Se a Axi atualizar o `product-schedule.pdf`, basta substituir o ficheiro e correr o script novamente. O parser extrai os dados diretamente do PDF.

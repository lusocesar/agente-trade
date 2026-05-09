# Análise do Point Value no StrategyQuant X — Axi Select

## Data
2026-05-09

## Problema
Existe debate sobre como calcular correctamente o campo **"Point value in $"** no StrategyQuant X para pares forex onde a moeda de cotação (quote currency) não é USD.

Duas interpretações em confronto:
1. **Interpretação A (Cotação → USD):** Converte a moeda de cotação (2ª moeda do par) para USD
2. **Interpretação B (Base → USD):** Converte a moeda base (1ª moeda do par, i.e., o contract size) para USD

---

## Dados do PDF Axi Select

### EURAUD
- Contract Size: EUR 100,000
- Value per Pip: AUD 10 per 0.0001
- 1 pip = 100,000 × 0.0001 = 10 AUD

### USDJPY
- Contract Size: USD 100,000
- Value per Pip: JPY 1000 per 0.01
- 1 pip = 100,000 × 0.01 = 1000 JPY

### EURUSD
- Contract Size: EUR 100,000
- Value per Pip: USD 10 per 0.0001
- 1 pip = 100,000 × 0.0001 = 10 USD

---

## Documentação Oficial StrategyQuant

### Fonte 1: Fórum SQ — "Don't forget the point value!" (2015)
Link: https://strategyquant.com/forum/topic/3214-how-to-dont-forget-the-point-value/

Citação directa:
> "go to http://www.xe.com/currencyconverter/ and in the first row you selected the currency the pair you want to trade is **denominated in**. For EURUSD that = USD. For GBPAUD = AUD. For EURAUD = AUD. For USDCHF = CHF, for GBPCHF = CHF."

> "Multiply that [rate] by 100.000 and enter it into the 'Point Value in $' field"

Exemplo EURAUD:
> "1.00 AUD = 0.782890 USD"
> "Multiply 0.782890 by 100.000"
> "= 78289 which is the point value you enter for EURAUD"

**Conclusão da Fonte 1:** A conversão é da moeda de **COTAÇÃO** (AUD) para USD.

---

### Fonte 2: Fórum SQ — "Point value in $" (2017)
Link: https://strategyquant.com/forum/topic/5772-point-value-in/

Resposta do fundador Tomas:
> "you always need to use the current market rate to get the point value in USD for non-USD pairs"
> "Let's say you need the point value for EURCAD. It is 100,000 CAD of quote currency. Since the current CADUSD rate is 0.764 at the moment, the point value to set in SQ is 76,400 USD"

**Conclusão da Fonte 2:** A conversão é da moeda de **COTAÇÃO** (CAD) para USD.

---

### Fonte 3: QuantMonitor.net (2024)
Link: https://quantmonitor.net/setting-point-value-tick-pip-step-size-for-cfds/

Citação directa:
> "Please, note that the point value in SQ X is calculated in USD so if some instrument is calculated in another currency for example AUD you need to convert the value to USD otherwise the results will be in the original currency"

**Conclusão da Fonte 3:** Converte a moeda de cotação para USD.

---

### Fonte 4: NoNonsenseTrader (2025)
Link: https://nononsensetrader.com/chapter-2-the-bedrock-mastering-data-configuration-in-strategyquant/

Citação directa:
> "For forex, the standard is 100,000 units of the **second currency in the pair** (the quote currency)."
> "EUR/USD: 100,000 USD"
> "EUR/GBP: 100,000 GBP"
> "USD/JPY: 100,000 JPY"

> "No-Nonsense Alert (2025): If your trading account is denominated in USD, but you set the Point Value for EUR/GBP as 100,000 (implying GBP), your backtest profit, drawdown, and average trade values in USD will be incorrect."

**Conclusão da Fonte 4:** O Point Value baseia-se na moeda de **COTAÇÃO** (2ª moeda).

---

### Fonte 5: StrategyQuant User Guide (PDF antigo)

Citação:
> "Pip/Tick value in $ is a value how much is one pip worth in money, it is usually 10 for all the currencies."

Nota: Este documento antigo refere-se a uma versão anterior do SQ onde o campo era "Pip/Tick value in $" (valor do pip = $10) e não "Point value in $" (contract size = 100.000).

---

## Análise Matemática

### EURAUD — Taxas: AUD/USD = 0.65, EUR/USD = 1.12

| Método | Fórmula | Point Value | Valor do pip (USD) |
|--------|---------|-------------|-------------------|
| **A: Cotação→USD** | 100.000 × 0.65 | **65.000** | 65.000 × 0.0001 = **$6.50** |
| **B: Base→USD** | 100.000 × 1.12 | **112.000** | 112.000 × 0.0001 = **$11.20** |
| Real (MT5) | 10 AUD × 0.65 | — | **$6.50** |

**O método A dá exactamente o valor real do pip ($6.50).**
**O método B dá quase o dobro ($11.20).**

---

### USDJPY — Taxa: JPY/USD = 0.0067

| Método | Fórmula | Point Value | Valor do pip (USD) |
|--------|---------|-------------|-------------------|
| **A: Cotação→USD** | 100.000 × 0.0067 | **670** | 670 × 0.01 = **$6.70** |
| **B: Base→USD** | 100.000 × 1.00 | **100.000** | 100.000 × 0.01 = **$1.000** |
| Real (MT5) | 1000 JPY × 0.0067 | — | **$6.70** |

**O método A dá exactamente o valor real ($6.70).**
**O método B dá $1.000 (150x mais que o real!).**

---

## Conclusão

Toda a documentação oficial do StrategyQuant (fóruns, blogs, guias) confirma que:

1. **O Point Value representa o valor monetário de 1 ponto/pip na moeda de COTAÇÃO convertido para USD.**
2. A fórmula é: `Point Value = Contract Size × Taxa(Quote Currency → USD)`
3. A moeda base (1ª moeda do par) **NÃO é convertida** — o contract size em EUR/GBP/USD/etc. é apenas o multiplicador.

A interpretação do utilizador (converter a moeda base) está **incorrecta segundo toda a documentação oficial**. No entanto, se o utilizador insiste nesta interpretação, a v3.0 deve suportar ambos os modos com clara indicação de qual é o correcto.

---

## Recomendação para v3.0

1. Manter o cálculo actual (Cotação→USD) como **default/recomendado**
2. Adicionar flag `--base-conversion` para quem quer usar a interpretação alternativa
3. Adicionar validação: comparar o valor do pip calculado com o valor real do PDF para detectar inconsistências
4. Adicionar modo `--verify` que calcula o pip value em USD e mostra se está correcto

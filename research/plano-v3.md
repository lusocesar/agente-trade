# Plano v3.0 — Axi SQX Tool

## Objectivo
Resolver definitivamente o debate do Point Value suportando ambas as interpretações de forma clara e documentada.

## Funcionalidades v3.0

### 1. Modo de cálculo duplo
- `--mode quote` (default): Point Value = Contract Size × Taxa(Quote→USD) — método oficial SQ
- `--mode base`: Point Value = Contract Size × Taxa(Base→USD) — interpretação alternativa

### 2. Validação automática
- `--verify`: Calcula o valor do pip em USD para ambos os métodos e mostra qual está mais próximo do valor real do PDF

### 3. Taxas de câmbio em tempo real
- Integração com API gratuita (exchangerate-api.com)
- Suporte para taxas manuais via ficheiro JSON

### 4. Exportação melhorada
- CSV, JSON, Preset TXT
- Adicionar coluna "pip_value_usd" para validação

### 5. Documentação integrada
- Adicionar `--docs` que mostra as referências e explica a diferença entre os métodos

## Cronograma
- 1 hora: Implementar modo dual + validação
- 30 min: Testar com todos os símbolos principais
- 30 min: Documentar

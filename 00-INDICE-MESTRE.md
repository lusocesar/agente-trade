# Índice Mestre — Knowledge Base Agente Trader

> **Última atualização:** 2026-05-07
> **Total:** 9 ficheiros de research, 8.406 linhas
> **Objetivo:** ponto único de entrada para navegar todo o conhecimento.

---

## Por onde começar

| Se queres... | Lê primeiro |
|---|---|
| Visão geral acionável de tudo | [`00-SINTESE-EXECUTIVA.md`](00-SINTESE-EXECUTIVA.md) |
| Saber o que falta investigar | [`00-LACUNAS-E-PROXIMOS.md`](00-LACUNAS-E-PROXIMOS.md) |
| Aprender SQX do zero | [`research-strategyquant-aprender.md`](research-strategyquant-aprender.md) |
| Construir o primeiro EA | [`research-strategyquant-x.md`](research-strategyquant-x.md) (workflow) + [`research-strategyquant-timeframes.md`](research-strategyquant-timeframes.md) (config por TF) |
| Escolher broker para correr live | [`research-brokers-ea-mt5.md`](research-brokers-ea-mt5.md) |
| Entrar em prop firms | [`research-funding-mode-propfirms.md`](research-funding-mode-propfirms.md) |
| Posicionar EApacksMT5 vs mercado | [`research-concorrencia-packs-ea.md`](research-concorrencia-packs-ea.md) |
| Entender o que ninguém te conta | [`research-open-secrets-algo-trading.md`](research-open-secrets-algo-trading.md) |
| Saber o que cada módulo do SQX faz | [`research-strategyquant-referencia-completa.md`](research-strategyquant-referencia-completa.md) |
| Ver produtos SQX fiáveis que existem (poucos) | [`research-produtos-sqx-fiaveis.md`](research-produtos-sqx-fiaveis.md) |

---

## Mapa por tópico (cross-reference)

### StrategyQuant X
| Aspecto | Ficheiro principal | Complementos |
|---|---|---|
| Visão geral, workflow, plano 30/60/90 | `research-strategyquant-x.md` | — |
| Cada módulo, building blocks, exporters | `research-strategyquant-referencia-completa.md` | — |
| Config por timeframe (M15, M30, H1, H4) | `research-strategyquant-timeframes.md` | — |
| Recursos para aprender (cursos, fóruns, livros) | `research-strategyquant-aprender.md` | — |
| Anti-overfit | `research-strategyquant-x.md` §3 | `research-strategyquant-timeframes.md` (por TF) + `open-secrets` §4 |
| Hardware/VPS | `research-strategyquant-x.md` §6 | `brokers-ea-mt5.md` (latência) + `open-secrets` §6 |

### Mercado e infra
| Aspecto | Ficheiro principal | Complementos |
|---|---|---|
| Brokers (11 cobertos) | `research-brokers-ea-mt5.md` | `open-secrets` §1 (mecânica B-book) |
| Prop firms (5 Tier 1 + 3 Tier 2) | `research-funding-mode-propfirms.md` | `research-strategyquant-x.md` §5 (resumo) + `open-secrets` §2 (modelo de negócio) |

### Negócio EApacksMT5
| Aspecto | Ficheiro principal | Complementos |
|---|---|---|
| Concorrência (vendedores e padrões) | `research-concorrencia-packs-ea.md` | `open-secrets` §5 (ciclo de vida real) + §8 (gurus) |
| Produtos SQX fiáveis no mercado | `research-produtos-sqx-fiaveis.md` | `research-concorrencia-packs-ea.md` (contexto mais amplo) |

### Sabedoria de comunidade
| Aspecto | Ficheiro |
|---|---|
| Edges legais que ninguém publica | `research-open-secrets-algo-trading.md` |
| Realidade dos números (pass rate, alpha decay) | `research-open-secrets-algo-trading.md` §2, §5 |

---

## Tamanho de cada ficheiro

| Ficheiro | Linhas | Foco |
|---|---|---|
| `research-strategyquant-referencia-completa.md` | 1.156 | Referência do programa SQX |
| `research-strategyquant-aprender.md` | 1.054 | Recursos de aprendizagem |
| `research-funding-mode-propfirms.md` | 1.024 | Regras profundas das prop firms |
| `research-brokers-ea-mt5.md` | 975 | 11 brokers comparados |
| `research-strategyquant-x.md` | 866 | Playbook prático SQX |
| `research-open-secrets-algo-trading.md` | 851 | Open secrets do setor |
| `research-strategyquant-timeframes.md` | 726 | Config por timeframe |
| `research-concorrencia-packs-ea.md` | 680 | Concorrência packs EAs |
| `research-produtos-sqx-fiaveis.md` | 656 | Produtos SQX fiáveis (spoiler: muito poucos) |

---

## Convenção de leitura

- Ficheiros com prefixo `00-` são **síntese** (curtos, navegáveis).
- Ficheiros `research-*` são **profundidade** (referência exaustiva).
- Cruzar sempre com [`00-LACUNAS-E-PROXIMOS.md`](00-LACUNAS-E-PROXIMOS.md) antes de tomar decisões — vários campos estão marcados como "(verificar)".

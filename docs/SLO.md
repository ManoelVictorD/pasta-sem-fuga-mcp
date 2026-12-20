# SLO

- Veredito da cerca em tempo de conferência local, sem rede: alvo p95 abaixo de 300 ms.
- Leitura legítima dentro da raiz: alvo p95 abaixo de 300 ms para arquivo dentro do teto.
- Demonstração no Pages: disponibilidade do GitHub Pages, conferida pelo workflow de uptime.
- Base do caso dentro da validade: workflow de frescor falha quando vence, antes de virar dado velho silencioso.

## Alerta por taxa de queima

Objetivo de disponibilidade da demonstração: 99% das verificações
horárias no mês, orçamento de erro de 1%. Queima de 6 ou mais em
janela longa de 24 h com janela curta de 1 h é incidente; 3 ou mais
em 72 h com 6 h é correção priorizada; 1 ou mais em 30 dias com 72 h
revisa o orçamento. Cálculo executável em `scripts/taxa_de_queima.py` e regra completa
em `docs/RUNBOOK.md`.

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

## Calibração da queima em múltiplas janelas (A196, ESP-10)

Complemento à regra de taxa de queima acima, nos termos do Google
SRE Workbook, capítulo 5: o alerta só dispara quando a janela
longa e a curta, um doze avos da longa, estão as duas acima do
limiar ao mesmo tempo. Na prática da sonda horária da demonstração:
chamado imediato com queima acima de 14,4 em 24 h confirmada nas
últimas 2 verificações, tarefa priorizada com queima acima de 3 em
72 h confirmada em 6 h e revisão de orçamento com queima acima de
1 em 30 dias confirmada em 72 h. Queima rápida chama na hora,
queima lenta vira tarefa, nunca o contrário. Cada disparo registra
precisão, cobertura, tempo de detecção e tempo de rearme, e a
rotação de especialistas relê essas medidas antes de mexer em
limiar.

## Quando chamar uma pessoa (ESP-20, 2026-12-31)

Pessoa chamada apenas diante de leitura fora da pasta autorizada
comprovada ou demonstracao publicada ensinando configuracao que
abre a cerca, havendo acao imediata (fechar a raiz, reverter a
versao, retirar a pagina) e instalacao exposta naquele momento.
Recusa de fuga registrada em auditoria nao chama ninguem: e o
comportamento esperado, e transformar protecao funcionando em
chamado treinaria a equipe a desligar o aviso.

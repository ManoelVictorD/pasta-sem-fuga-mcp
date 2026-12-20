# Design: pasta-sem-fuga-mcp

## Identidade: cerca de tábuas ameixa

Pasta cercada por tábuas verticais ameixa, violeta e magenta sobre fundo lilás com grade de cerca, título em fonte mono como caminho de terminal, cartão com borda firme e sombra deslocada. Tokens versionados em `docs/styles.css`: `--fundo #f3eef7`, `--ameixa #2b1b3d`, `--violeta #5b2ea6`, `--magenta #b3125f`, `--verde #146c43`. Nunca paleta de outro projeto, nunca genérico.

## Regras aplicadas

Hierarquia com uma ideia dominante por tela, respiro, contraste WCAG AA, estados aguardando, permitido e bloqueado, carregando e erro com tentar de novo, foco visível, hover, active e desabilitado, toque mínimo de 44px, responsivo desktop, tablet e mobile sem sobreposição, corte ou overflow, movimento reduzido respeitado. Screenshots dos três viewports olhados e baselines versionadas, gate conjunto de regressão visual, axe e console zero no CI.

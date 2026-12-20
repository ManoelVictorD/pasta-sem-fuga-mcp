# Produto

Para quem conecta o agente aos arquivos do projeto via MCP e quer a pasta autorizada respeitada por construção, sem confiar no `validatePath()` da biblioteca. Dor real: path traversal no servidor MCP de arquivos deixa o agente ler fora da pasta, como no CVE-2026-150238 publicado em 17/12/2026. Diferente de servidor de transporte e de consulta: este é o confinamento do disco, somente leitura.

## Produto, persona e métricas (ESP-01)

Jobs-to-be-done (JTBD): Quando o agente lê arquivos pela ferramenta, quero a pasta autorizada respeitada por construção, para nenhum caminho escapar da cerca.

Métrica North Star: Leituras legítimas dentro da raiz atendidas com auditoria sem conteúdo.

Métrica de guarda: Caminho fora da raiz, symlink e arquivo sensível são sempre recusados, sem escrita nem rede.

Critério de aceite: fluxo principal funciona como documentado, com estados de erro claros, acessível por teclado com foco visível e movimento reduzido, e regressão coberta por teste automatizado no CI.

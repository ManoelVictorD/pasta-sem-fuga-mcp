# Produto

Para quem conecta o agente aos arquivos do projeto via MCP e quer a pasta autorizada respeitada por construção, sem confiar no `validatePath()` da biblioteca. Dor real: path traversal no servidor MCP de arquivos deixa o agente ler fora da pasta, como no CVE-2026-150238 publicado em 17/12/2026. Diferente de servidor de transporte e de consulta: este é o confinamento do disco, somente leitura.

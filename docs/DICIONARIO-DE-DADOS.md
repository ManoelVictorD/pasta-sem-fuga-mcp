# Dicionário de dados

| Campo | Onde | Significado |
|---|---|---|
| `cve.id` | `data/caso.json` | Identificador do caso de referência |
| `cve.data_publicacao` | `data/caso.json` | Data registrada na fonte, 2026-12-17 |
| `cve.versao_corrigida` | `data/caso.json` | Null enquanto a fonte não informar |
| `contexto.cves_mcp_catalogo` | `data/caso.json` | Total do catálogo na data registrada, com críticos ao lado |
| `versao` | `data/caso.json` | Versão da base, ano, mês e dia da geração |
| `validade_ate` | `data/caso.json` | Data em que a base precisa de revisão de fonte |
| `motivo` | auditoria e recusa | Motivo curto da decisão, sem conteúdo |
| `caminho_hash` | auditoria | Resumo SHA-256 truncado, sem caminho em claro |
| `bytes` | auditoria e leitura | Quantidade lida, com truncamento declarado |

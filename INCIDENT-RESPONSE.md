# Resposta a incidente: pasta-sem-fuga-mcp

## Cenário exercitado número 1: tentativa de fuga de pasta

Pedido com subida, absoluto, symlink ou arquivo sensível é recusado e registrado na auditoria com veredito e resumo, sem conteúdo. Resposta: conferir a auditoria pela ferramenta `consultar_auditoria`, identificar a origem do pedido no cliente MCP e tratar o conteúdo que induziu o pedido como não confiável.

## Se algo fora da raiz tiver sido lido

1. Pare o servidor e preserve a auditoria.
2. Liste o que foi lido pelos resumos e horários, cruze com o cliente MCP.
3. Trate segredo lido como vazado: rotacione credencial e chave alcançadas.
4. Abra relato privado conforme `SECURITY.md`, sem colar conteúdo sensível.
5. Correção entra com teste de fuga nomeado pelo caso, suíte completa verde e nova versão.

## Contato

Relato privado pelo GitHub, ver `SECURITY.md` e `docs/.well-known/security.txt`.

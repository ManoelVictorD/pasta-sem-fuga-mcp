# Arquitetura

```text
cliente MCP (agente)
  | stdio, sem rede
  v
server.py: oito ferramentas, instruções de dado nunca instrução
  v
tools.py: limite de chamadas, auditoria, respostas JSON
  v
confinamento.py: forma, canonicalização, symlink, abertura por descritor
  v
raízes autorizadas pelo dono na configuração (somente leitura)
```

Decisões: raiz nunca vem do pedido; symlink nunca é seguido, nem para dentro; sensível é recusado mesmo dentro; sem raiz, fechado. Base do caso versionada em `data/caso.json`, sincronizada para pacote e demonstração por script conferido no CI.

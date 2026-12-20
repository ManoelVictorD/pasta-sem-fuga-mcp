# ADR 0001: confinamento por construção, symlink nunca seguido

Data: 20/12/2026. Estado: aceito.

Contexto: validar caminho por prefixo de texto é a falha do caso CVE-2026-150238. Conferir e depois abrir pelo nome deixa corrida TOCTOU entre checagem e leitura. Seguir symlink para dentro da raiz parece inofensivo, mas transforma cada link em exceção para auditar.

Decisão: raiz só na configuração do dono, caminho relativo com forma fechada, canonicalização com resolução de symlink antes da conferência, abertura componente a componente por descritor com O_NOFOLLOW, sensível recusado mesmo dentro, somente leitura.

Consequência: symlink legítimo para dentro não é seguido e o dono aponta a raiz para a pasta real. Em troca, cada recusa tem motivo estável e teste nomeado na suíte de fuga.

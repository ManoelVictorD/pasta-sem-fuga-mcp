# Modelo de ameaças: pasta-sem-fuga-mcp

## Ativos

Arquivos fora da pasta autorizada, arquivos sensíveis dentro dela, integridade do disco do dono e o registro de auditoria.

## Fronteiras

Quem chama a ferramenta é entrada não confiável: agente processando conteúdo de terceiro pode pedir qualquer caminho. A raiz autorizada é decisão do dono na configuração, nunca do pedido. Transporte stdio local, sem rede.

| Ameaça | Controle | Teste |
|---|---|---|
| Subida de pasta com ../ em qualquer componente | Recusa na forma, antes do disco | `test_forma_recusada` |
| Caminho absoluto, unidade do Windows, UNC, barra invertida | Recusa na forma | `test_forma_recusada` |
| Travessia codificada em percentual, NUL, controle | Recusa na forma | `test_forma_recusada` |
| Symlink dentro da raiz apontando para fora | Resolução antes da conferência, destino fora recusa | `test_symlink_para_fora_recusado` |
| Symlink para dentro usado como atalho | Nunca seguido, abertura com O_NOFOLLOW | `test_symlink_para_dentro_tambem_nao_segue` |
| Corrida TOCTOU: troca por symlink entre checagem e leitura | Abertura componente a componente por descritor com O_NOFOLLOW, descritor conferido | `test_corrida_toctou_symlink_trocado_na_abertura` |
| Arquivo sensível dentro da raiz (.env, chave, credencial) | Recusa por nome sensível | `test_forma_recusada`, `test_fuga_pelas_ferramentas` |
| Nome reservado do Windows e fluxo alternativo | Recusa na forma | `test_forma_recusada` |
| Dispositivo, FIFO, socket, arquivo gigante | Só arquivo regular, teto com truncamento declarado | `test_teto_de_leitura_trunca` |
| Sem raiz configurada virar leitura livre | Fechado por padrão, raiz do sistema recusada | `test_sem_raiz_fecha_por_padrao`, `test_raiz_invalida` |
| Auditoria vazar conteúdo ou caminho | Só veredito, motivo, resumo e bytes | `test_auditoria_sem_conteudo` |
| Injeção de prompt pedindo fuga | Pedido é caminho, nunca instrução; cerca decide | `test_fixtures_nao_escapam` |
| Abuso por volume de chamadas | Limite por ferramenta por minuto | rate limit nas ferramentas |
| Escrita ou execução pelo agente | Superfície somente leitura, sem rede, sem comando | E2E lista as oito ferramentas |

## Cobertura da baseline

- **A57 a A64, servidor MCP:** transporte sem rede, ferramenta de conjunto fechado, argumento validado por modelo fechado, saída como dado, limite de chamadas, auditoria sem segredo, caso versionado com frescor, detecção e resposta exercitada em `INCIDENT-RESPONSE.md`.
- **Confinamento:** canonicalização, resolução de symlink antes da checagem, abertura por descritor contra TOCTOU, sensível recusado, tetos declarados.
- **A49 detecção:** canário plantado em 20/12/2026 no README e aqui, com trava `canary-trava` conferindo presença por leitura de arquivo, nunca acessando a URL.

Canário de detecção plantado em 20/12/2026: https://l1ia0bzpo4rtio1l6sargj701.canarytokens.com/ presente também no README, conferido por leitura de arquivo pela trava `canary-trava`. A URL nunca é acessada pela automação. Acesso indica leitura indevida fora do fluxo esperado e alerta o mantenedor.

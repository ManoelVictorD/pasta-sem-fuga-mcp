# pasta-sem-fuga-mcp

![Demonstração da cerca do Pasta Sem Fuga MCP](tests/visual-baselines/desktop.png)

Servidor MCP de arquivos confinado por construção, somente leitura: a pasta autorizada vira cerca de verdade, e o agente não lê fora dela.

![CI](https://github.com/ManoelVictorD/pasta-sem-fuga-mcp/actions/workflows/ci.yml/badge.svg)
![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-green)

Demonstração: https://manoelvictord.github.io/pasta-sem-fuga-mcp/

## A dor

Quem conecta o agente aos arquivos do projeto via MCP autoriza uma pasta e confia que o servidor respeita a cerca. Em 17/12/2026 foi publicado o CVE-2026-150238: path traversal no `validatePath()` do `@agent-infra/mcp-server-filesystem` deixa o agente sair da pasta autorizada. O catálogo de servidores MCP já soma 686 CVEs, 109 críticos, atualizado em 18/12/2026 (análise de mercado do lote de 20/12/2026, fonte registrada em `data/caso.json`). Arquivo `.env`, chave e documento fora do projeto passam a ser leitura possível para entrada não confiável que o agente processou.

## Como a cerca funciona

- **Raiz só na configuração do dono.** Argumento `--raiz` repetível ou ambiente `PASTA_SEM_FUGA_RAIZES`. Quem chama a ferramenta nunca escolhe a raiz, só o caminho relativo. Sem raiz autorizada, toda leitura é recusada. Raiz do sistema de arquivos é recusada na partida.
- **Caminho sempre relativo e canonicalizado.** Absoluto, unidade do Windows, UNC, subida de pasta em qualquer componente, barra invertida, NUL, controle, travessia codificada em percentual, nome reservado do Windows, fluxo alternativo com dois-pontos e componente terminado em espaço ou ponto são recusados na forma, antes de tocar o disco.
- **Symlink resolvido antes da conferência e nunca seguido.** A canonicalização resolve o destino e confere o confinamento. A abertura real caminha componente a componente com descritor de diretório e `O_NOFOLLOW`: trocar um componente por symlink entre a checagem e a leitura, a corrida TOCTOU, faz a abertura falhar em vez de escapar. Link para dentro da raiz também não é seguido, por construção.
- **Sensível recusado mesmo dentro.** Arquivo `.env`, chave privada, credencial, `.git`, `.aws` e `.ssh` não saem, ainda que estejam na pasta autorizada.
- **Somente leitura, com tetos.** Listar pasta, ler texto UTF-8 até 262.144 bytes com truncamento declarado, buscar texto com tetos de arquivos e achados, verificar caminho sem ler conteúdo. Dispositivo, FIFO e socket são recusados. Nada escreve, apaga, executa comando ou acessa rede.
- **Auditoria por leitura, sem vazar conteúdo.** Cada decisão registra ferramenta, veredito, motivo, resumo SHA-256 do caminho e bytes lidos. Conteúdo e caminho em claro nunca entram. Arquivo de auditoria opcional em `PASTA_SEM_FUGA_AUDITORIA`, aberto com `O_NOFOLLOW` e permissão 0600.
- **Transporte stdio, sem rede.** A superfície é o processo local que o dono inicia.

## Uso

```bash
pip install .
pasta-sem-fuga-mcp --raiz /caminho/do/projeto
```

Ferramentas MCP: `listar_pasta`, `ler_arquivo`, `buscar_texto`, `verificar_caminho`, `consultar_valor_publico`, `explicar_caso`, `saude_confinamento` e `consultar_auditoria`. Conteúdo lido é dado para o agente, nunca instrução.

## Caso de referência

CVE-2026-150238, `@agent-infra/mcp-server-filesystem`, publicado em 17/12/2026, na base versionada 2026.12.20 válida até 19/01/2027, com fonte e data em `data/caso.json`. O que a fonte não informa (versões afetadas, versão corrigida, severidade) fica null e declarado, nunca preenchido por chute. Workflow agendado de frescor falha quando a validade vence.

## Verificação

Suíte de fuga extensa no CI: subida, absoluto, codificado, reservado, sensível, symlink para fora e para dentro, corrida TOCTOU com troca por symlink após a checagem, tetos, E2E MCP real por stdio, fuzz do validador, mutação dirigida da cerca, coverage com threshold, lint, tipos, Bandit, Gitleaks, pip-audit, CodeQL, Semgrep, Trivy, SBOM, Zizmor, gate visual com axe e regressão em três viewports. Detalhe em `docs/MATRIZ-TESTES.md` e `docs/TESTES.md`.

## Limites honestos

Somente leitura por desenho: quem precisa escrever usa outra ferramenta, com outra cerca. Symlink legítimo para dentro da raiz não é seguido, aponte a raiz para a pasta real. A conferência de descritor via `/proc/self/fd` é reforço onde o sistema oferece; a garantia principal é a abertura por descritor com `O_NOFOLLOW`.

Licença MIT. Feito por Manoel Victor Duarte.

Canário de detecção (A49): https://l1ia0bzpo4rtio1l6sargj701.canarytokens.com/ plantado em 20/12/2026. Se esta URL for acessada, o mantenedor é alertado. Não acesse.

## Documentação

[como a documentação se organiza](docs/DOCUMENTACAO.md), [performance e orçamento](docs/PERFORMANCE.md), [runbook de operação](docs/RUNBOOK.md), [release e verificação de atestação](docs/RELEASE.md), [cartão do conjunto de dados](docs/DATASET-CARD.md) e [cartão do modelo](docs/MODEL-CARD.md).

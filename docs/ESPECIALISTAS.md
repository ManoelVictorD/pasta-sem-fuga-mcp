# Especialistas por disciplina: pasta-sem-fuga-mcp (ESP-01 a ESP-21)

Nascimento em 20/12/2026. Numeração conferida contra o ROSTER oficial, na passada ESP-01 a ESP-07: cada código abaixo é o departamento do ROSTER, sem disciplina inventada. Veredito por especialista: PASSA ou N/A por superfície inexistente com motivo. Referência, decisão e evidência em `docs/ARSENAL-2026-12-20.md`.

| Especialista | Disciplina | Veredito | Evidência ou motivo |
|---|---|---|---|
| ESP-01 | Produto/requisitos | PASSA | dor da fuga de pasta no MCP de arquivos, produto em `docs/PRODUTO.md`, caso versionado com validade |
| ESP-02 | Arquitetura de software | PASSA | cerca separada em confinamento, ferramentas e servidor, decisão em `docs/ARQUITETURA.md` e ADR 0001 |
| ESP-03 | UX/UI/design system | PASSA | identidade cerca ameixa com tokens em `docs/styles.css`, hierarquia e contraste AA, `docs/DESIGN.md` |
| ESP-04 | Front-end | PASSA | demonstração sem innerHTML, CSP restritiva, estados completos, console zero, interface sem monolito |
| ESP-05 | Back-end/API | PASSA | contrato em `docs/API.md`, stdio sem rede, somente leitura, confinamento por construção e tetos |
| ESP-06 | Dados/BI | PASSA | base do caso versionada com fonte e validade, dicionário em `docs/DICIONARIO-DE-DADOS.md` e workflow de frescor; sem banco, estado é auditoria em memória e arquivo opcional do dono |
| ESP-07 | Mobile/PWA | PASSA | demonstração web responsiva nos três viewports, toque de 44px e safe-area; aplicativo nativo e PWA instalável N/A em `docs/MOBILE.md` |
| ESP-08 | Desktop | N/A | sem app desktop: superfície inexistente, servidor local do operador com demonstração estática no Pages |
| ESP-09 | IoT/embarcados | N/A | sem firmware nem hardware: superfície inexistente |
| ESP-10 | Cloud/DevOps/SRE | PASSA | workflows por SHA com actions.lock e concurrency, SLO em `docs/SLO.md`, rollback em `docs/ROLLBACK.md` |
| ESP-11 | Segurança ofensiva | PASSA | suíte de fuga extensa, TOCTOU exercitado, testes adversariais de IA e canário A49 |
| ESP-12 | Segurança defensiva/AppSec | PASSA | canonicalização, symlink nunca seguido, descritor com O_NOFOLLOW, sensível recusado, ZAP na demonstração |
| ESP-13 | Privacidade/LGPD/governança de IA Aplicada | PASSA | sem telemetria, auditoria sem conteúdo e sem caminho em claro, `PRIVACY.md` |
| ESP-14 | QA/testes | PASSA | unidade, propriedade, E2E, coverage com ratchet, mutação, fuzz e matriz em `docs/MATRIZ-TESTES.md` |
| ESP-15 | Performance | PASSA | orçamento de bytes medido, carga k6 com p95 e erro sob teto, `lighthouserc.json` |
| ESP-16 | Acessibilidade | PASSA | axe, skip link com âncora, foco visível, aria-live, alvo de toque, movimento reduzido e teclado em `scripts/teclado-check.py` |
| ESP-17 | Código limpo/higiene | PASSA | lint, formato, tipos e Bandit no CI, módulos pequenos por responsabilidade, português do Brasil conferido no render |
| ESP-18 | Documentação/DX | PASSA | README com screenshot, modelo de ameaças, matriz, API, arquitetura e design no repositório |
| ESP-19 | Release/supply chain | PASSA | pins por versão e SHA, lock de workflows, SBOM, Dependabot com cooldown e release fechada em `.github/workflows/release.yml` |
| ESP-20 | Observabilidade/incidente | PASSA | auditoria de cada decisão, `INCIDENT-RESPONSE.md` exercitado, canário A49 e SLO |
| ESP-21 | Dados/ML/IA Aplicada | PASSA | superfície de agente e MCP com testes adversariais de IA, saída de modelo tratada como não confiável e segunda verificação sobre evidência bruta |

CodeQL em matriz com todas as linguagens presentes (`javascript-typescript`, `python`), `queries: security-extended` e categoria própria por linguagem, para nenhuma linguagem com código ficar sem SAST.

## Práticas itemizadas ESP-08 a ESP-14 (baseline A127/A128, 2026-12-20)

Veredito prática a prática, aplicável onde a superfície existe e N/A
só por superfície inexistente, conferido ao vivo nesta passada.

- ESP-08 Desktop: N/A, sem aplicativo desktop empacotado: superfície inexistente.
- ESP-09 IoT/embarcado: N/A, sem firmware nem hardware: superfície inexistente.

- ESP-10 Cloud/DevOps/SRE: sem servidor próprio nem nuvem paga; IaC,
  multi-AZ, IAM, cofre de segredo de nuvem, drift e FinOps são N/A por
  superfície inexistente (custo zero, GitHub Pages e Actions). SLO e
  orçamento de erro em `docs/SLO.md`, rollback em `docs/ROLLBACK.md`,
  entrega progressiva com canary de tráfego é N/A sem tráfego próprio:
  a promoção é o merge com CI verde e o rollback é a release anterior.
  Game day de resiliência é N/A sem serviço operado; a resiliência
  provada é a recuperação pela release anterior.
- ESP-11 Segurança ofensiva: superfície mapeada e ameaças em
  `THREAT-MODEL.md` (leitura STRIDE por ativo e fronteira), classes
  IDOR, corrida e exfiltração tratadas conforme a superfície abaixo,
  red team do próprio produto registrado em `docs/TESTE-ADVERSARIO.md`
  quando existe e purple team como validação de detecção pelo canário
  A49 e pelos scanners bloqueantes do CI.
- ESP-12 AppSec: OWASP SAMM como referência de maturidade; SCA com
  ferramenta e gate nomeados no CI (Dependabot com cooldown, Socket,
  Trivy e auditoria do ecossistema), DAST ZAP com `fail_action: true` e
  `.zap/rules.tsv` só com header impossível no GitHub Pages, lockfile
  íntegro conferido na instalação do CI, assinatura de artefato pela
  atestação do workflow de release com SBOM. VEX é N/A sem advisory não
  aplicável aberto; havendo um, o VEX nasce com ele. Análise de
  alcançabilidade: CodeQL e Semgrep no código próprio; govulncheck é
  N/A sem Go. Revisão obrigatória de pull request é N/A sem time: o
  gate é o CI bloqueante com CODEOWNERS.
- ESP-14 QA: pirâmide declarada em `docs/MATRIZ-TESTES.md` (muita
  unidade, integração e adversarial no meio, E2E e visual no topo),
  flaky zero: quarentena só com dono e prazo escritos na matriz, nunca
  teste desligado em silêncio; dados de teste isolados, sintéticos e
  limpos após a rodada; teste exploratório por sessão com charter
  registrado na matriz quando a superfície de UI muda.
- ESP-11 (superfície deste repositório): IDOR aqui é fuga da raiz autorizada: classe de teste central da suíte; corrida TOCTOU exercitada com descritor O_NOFOLLOW e symlink nunca seguido; exfiltração contida pela cerca, pelo teto de bytes e pela recusa de arquivo sensível.
- ESP-13 Privacidade/LGPD/governança de IA Aplicada: sem telemetria, auditoria sem conteúdo e sem caminho em claro, retenção do registro sob controle do dono com permissão 0600, base legal como ausência de tratamento de dado pessoal em `PRIVACY.md`; governança de IA Aplicada: quem chama é agente não confiável e a raiz é decisão do dono, sem decisão automatizada sobre pessoa; Shadow AI inventariado como superfície: servidor MCP novo do operador entra pela mesma cerca, nunca por fora dela.

## Práticas itemizadas ESP-15 a ESP-21 (baseline A129/A130, 2026-12-20)

Veredito prática a prática, aplicável onde a superfície existe e N/A
só por superfície inexistente, conferido ao vivo nesta passada.

- ESP-15 Performance: aplicado. Orçamento medido no CI e
  `lighthouserc.json` com LCP até 2,5 s, CLS até 0,1, bloqueio até
  200 ms e teto de JavaScript e CSS do resumo de recursos.
  Core Web Vitals de campo medidos no aparelho por
  `observabilidade-ui.js`, com diagnóstico de INP por Long Animation
  Frames: quadro acima de 50 ms com bloqueio e script causador.
  RAIL, CSS crítico, preload, cache e perfil antes de otimizar
  declarados em `docs/PERFORMANCE.md`; teste de carga com p95 e p99 além do erro em `tests/carga.k6.js`. HTTP/2 ou superior é o
  do GitHub Pages onde a demonstração mora, sem servidor próprio
  para declarar; índice de banco e N+1 são N/A sem banco próprio.
- ESP-16 Acessibilidade: aplicado e verificado. Skip link com âncora
  real, landmarks, rótulos e regiões vivas nomeados, foco visível,
  alvo de toque de 44 por 44 px e linguagem simples. Critérios novos
  da WCAG 2.2 conferidos um a um: foco não obscurecido (2.4.11) sem
  elemento fixo cobrindo o foco e com margem de rolagem nos alvos,
  arrastar com alternativa de toque simples (2.5.7) sem gesto de
  arrastar obrigatório, alvo mínimo (2.5.8) acima do piso interno de
  44, ajuda consistente (3.2.6) no mesmo lugar em toda tela, entrada
  redundante evitada (3.3.7) sem pedir de novo o que já foi dado e
  autenticação acessível (3.3.8) sem teste de memória onde houver
  entrada. Axe executável e teclado conferidos no CI.
- ESP-17 Código limpo: aplicado. `.editorconfig` e `.gitattributes`
  presentes, lint, formato e typecheck reais reprovando no CI,
  cache e artefato gerado fora do versionamento, conventional
  commits declarados no `CONTRIBUTING.md`, refatoração protegida por
  teste de caracterização antes de mexer no comportamento. Knip é superfície inexistente sem `package.json` de produto; código morto em Python é cobrado por ruff (regras F) no CI e os scripts avulsos são entradas nomeadas do CI.
- ESP-18 Documentação e DX: aplicado. README com o que é, por que,
  como usar e captura da interface; `CONTRIBUTING.md`,
  `CODE_OF_CONDUCT.md`, templates de issue e de pull request,
  `CHANGELOG.md` no formato Keep a Changelog e `SUPPORT.md`.
  Documentação nos quatro modos do Diátaxis declarada em
  `docs/DOCUMENTACAO.md`, exemplo executável como está escrito,
  link relativo quebrado zero conferido por ferramenta no CI e
  onboarding pelo caminho do README em minutos. Documentação
  versionada separada é N/A sem versão pública paralela: o documento
  acompanha a release.
- ESP-19 Release e supply chain: aplicado. Tag SemVer com release e
  notas por versão, SBOM anexado e atestação de proveniência do
  workflow de release. Canal estável e de prévia declarados em
  `docs/RELEASE.md`, com verificação da atestação por quem consome
  em `scripts/verificar-atestacao.sh`, identidade do assinante
  conferida e caminho offline com bundle registrado.
- ESP-20 Observabilidade: aplicado. Fronteira de erro acessível na
  interface por `observabilidade-ui.js`, sem vazar dado pessoal.
  Runbook em `docs/RUNBOOK.md` com sinais, recuperação, postmortem
  sem culpa, painel de operação e custo de observabilidade zero
  declarado. Alerta de uptime que fecha só na recuperação e alerta
  por taxa de queima do orçamento de erro em janelas múltiplas no
  runbook e em `docs/SLO.md`, com calculadora executável. Métricas
  RED em serviço e USE em recurso declaradas por superfície no
  runbook; tracing distribuído é N/A sem serviço próprio em rede e
  log estruturado vale onde há serviço, sem dado pessoal.
- ESP-21 Dados, ML e IA Aplicada: aplicado: cartão de modelo em `docs/MODEL-CARD.md` e cartão do conjunto de dados em `docs/DATASET-CARD.md`; avaliação dourada e adversarial no CI, precisão medida pela suíte, viés e deriva declarados, saída tratada como não confiável, alternativa sem automação e humano decidindo. Avaliação humana amostral com rubrica e avaliador independente declarada nos cartões.

## Veredito ESP-20 em 2026-12-23 (frente RUNBOOK-B)

ESP-20 PASSA em 2026-12-23: runbook MCP generico identico ao do somente-leitura-mcp substituido por roteiro especifico do pasta-sem-fuga-mcp, preservando taxa de queima, observabilidade local e SLO p95 de 300 ms, e somando sintomas de fuga e symlink, comandos reais check_frescor.py, update_caso.py e verificar-atestacao.sh e a variavel PASTA_SEM_FUGA_AUDITORIA. Evidencia: docs/RUNBOOK.md neste commit e CI do HEAD.

## ESP-01 Produto: passada de 26/12/2026

Veredito ESP-01: PASSA nesta passada, amarrado ao HEAD base `e3c0f2cd330f60e9244e9dcefb4b6ab42f3f425f` e ao commit filho direto desta passada, que contém este registro; o HEAD final publicado e o CI são conferidos no relatório do grupo H da passada de 26/12/2026 às 06:15. Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia: feature toggles com ciclo de vida, árvore de oportunidade e solução com North Star sem telemetria afirmada, Kano com 10 itens, 2 por classe nas classes obrigatória, desempenho, atrativa, indiferente e reversa, CD3 com 5 candidatos ordenados pela razão, pré-mortem com 5 causas com mitigação, sinal ou decisão e dono, mapeamento de suposições em desejabilidade, viabilidade e factibilidade com importância, evidência, teste do quadrante importante sem evidência e decisão registrada, e mapa de impacto de Gojko Adzic com ator, impacto, entregável e suposição testável. Nenhum número, usuário, métrica ou amostra inventado; hipótese registrada como hipótese. Vereditos existentes das demais disciplinas preservados sem alteração.

## Passada ESP-08 a ESP-14 de 2026-12-30 (13:30, frente A, práticas A196)

Base relida no remoto antes da edição: `4ccb59118f638cc202c810f780ef1f8da4ea8b48`. ESP-10 PASSA em `docs/SLO.md`: calibração da queima com janela
curta confirmando a longa e registro de precisão, cobertura,
detecção e rearme. ESP-12 PASSA em `SECURITY.md` com causa raiz da
dependência vulnerável removida e varredura de superfície das
demais. ESP-13 PASSA em `PRIVACY.md` sobre caminhos e auditoria
após desconectar o agente. ESP-14 PASSA em
`tests/test_pares_a196.py`, pares de termo, caminho e raiz com
falha fechada nas combinações inválidas. ESP-08 N/A: servidor MCP
local sem aplicativo desktop para macOS. ESP-09 N/A: sem
dispositivo ou firmware. ESP-11 N/A: transporte somente stdio,
sem rota HTTP para adulterar método, conferido em `server.py`.
Sem declaração de conformidade integral da frota.

## ESP-15 a ESP-21 (2026-12-31)

Se a cerca falha, o agente le o que nao devia: documento pessoal,
segredo, pasta vizinha inteira. Este servidor MCP existe para a
pasta autorizada ser limite de verdade, somente leitura. Matriz:

| Pratica | Veredito | Evidencia |
| --- | --- | --- |
| ESP-15 imagem responsiva | N/A | busca por img, picture, fundo raster e new Image sem imagem de conteudo; captura da demonstracao vive no README |
| ESP-16 titulo por vista | PASSA | docs/index.html intitula a cerca da pasta que o agente pode ler; pagina unica |
| ESP-17 excecao nao ignorada | PASSA | arquivo que foge da cerca fora da busca com justificativa no lugar; check-links idem |
| ESP-18 ambiente documentado | PASSA | .env.example novo com raizes e auditoria sem valor real; protecao de .env no .gitignore |
| ESP-19 revisao de dependencia | PASSA | dependency review so em pull_request, fail-on-severity high, action fixada por SHA |
| ESP-20 alerta acionavel | PASSA | criterio de chamado proprio em docs/SLO.md para a demonstracao e o servidor |
| ESP-21 esquema de dados de modelo | N/A | sem treino, inferencia ou biblioteca de modelo; confinamento e regra de caminho |

A variavel que abre a cerca e justamente a que nao pode vir com
exemplo preenchido apontando para pasta real de ninguem: o exemplo
nomeia e explica, o valor fica com quem instala. Recusa de fuga
durante a busca nao e erro escondido, e a cerca trabalhando, e a
justificativa ficou escrita onde a captura acontece.

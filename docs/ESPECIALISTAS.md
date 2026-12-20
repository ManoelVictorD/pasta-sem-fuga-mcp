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

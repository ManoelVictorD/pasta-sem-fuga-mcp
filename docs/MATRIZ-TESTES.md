# Matriz de testes: pasta-sem-fuga-mcp (A65)

Ferramenta real com comando, nunca só menção. Threshold e orçamento são ratchet medido no nascimento: sobem em passadas seguintes, nunca descem abaixo do já alcançado.

| Camada | Ferramenta real | Comando | Nascimento |
|---|---|---|---|
| Unidade e fuga | pytest | `pytest -q tests/test_confinamento.py` | suíte de fuga extensa: forma, symlink, TOCTOU, tetos |
| Ferramentas | pytest | `pytest -q tests/test_tools.py` | leitura, busca, veredito, auditoria sem conteúdo |
| E2E MCP real | cliente MCP por stdio | `pytest -q tests/test_e2e_mcp.py` | lista as oito ferramentas, lê dentro e recusa fora |
| Adversarial de IA | fixtures de injeção | `python scripts/ia_adversarial_check.py` | injeção vira caminho recusado |
| Coverage com threshold | pytest-cov e coverage | `pytest -q --cov=pasta_sem_fuga_mcp` | medido no nascimento, `fail_under` ratchet em `pyproject.toml` |
| Mutação com break | mutação dirigida da cerca | `python scripts/mutation_check.py` | 5 mutantes, todos precisam morrer, workflow agendado |
| Fuzz | atheris | `python fuzz/fuzz_validate.py` | caminho arbitrário nunca quebra nem escapa, workflow agendado |
| Lint, formato e tipos | ruff, mypy, bandit | comandos no CI | bloqueante |
| Segredo | Gitleaks | workflow no CI | histórico completo |
| Dependência | pip-audit, Trivy, Dependabot com cooldown de 7 dias | workflows no CI | bloqueante |
| SAST | CodeQL security-extended e Semgrep | workflows no CI | SARIF no code scanning |
| SBOM | Syft SPDX | workflow no CI | artefato de 30 dias |
| Axe | axe-core com jsdom | `node scripts/axe-check.mjs` | zero critical e serious |
| Regressão visual | Playwright, 3 viewports | `python scripts/visual_regression.py` | baselines versionadas, tolerância 2% entre ambientes |
| Console silencioso | Playwright ouvindo console e pageerror | `python scripts/check_console.py` | zero mensagens nos 3 viewports |
| Performance | orçamento de bytes da demonstração | `node scripts/perf-budget.mjs` | medido e teto em `scripts/perf-budget.json` |
| Carga | k6 contra a demonstração | `k6 run tests/carga.k6.js` | p95 abaixo de 300 ms, erro abaixo de 5%; servidor stdio sem HTTP é N/A para carga de rede |
| Frescor de dados | validade da base e workflow agendado | `python scripts/check_frescor.py` | base 2026.12.20 válida até 19/01/2027 |
| Canário A49 | trava por leitura de arquivo | workflow `canary-trava` | URL no README e no THREAT-MODEL, nunca acessada |

Camadas sem superfície: firmware e HIL são N/A, não há hardware. Banco de dados e migração são N/A, não há banco. Mobile nativo é N/A, a demonstração é web responsiva conferida nos 3 viewports. Pagamento é N/A, nada é cobrado. HTTP é N/A, o transporte é stdio sem rede.

## Gate dos 9 auditores (AUD-01 a AUD-09, nascimento)

Veredito registrado em `docs/AUDITORIA-ESPECIALIZADA.md`, especialistas ESP-01 a ESP-21 em `docs/ESPECIALISTAS.md`, arsenal em `docs/ARSENAL-2026-12-20.md`. Push novo invalida o veredito do que mudou e pede reauditoria do afetado.

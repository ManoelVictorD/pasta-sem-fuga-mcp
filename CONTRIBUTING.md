# Como contribuir

Obrigado pelo interesse. Este projeto segue um padrão alto de segurança e qualidade, e toda contribuição passa pelo mesmo gate.

1. Abra uma issue descrevendo a dor real antes de código grande.
2. Rode localmente: `pip install -r requirements-dev.txt`, `pip install -e .`, `pytest -q --cov=pasta_sem_fuga_mcp`.
3. Lint e tipos: `ruff check src tests fuzz scripts`, `ruff format --check src tests fuzz scripts`, `python -m mypy src`.
4. Mudança na cerca exige teste novo de fuga ou de leitura legítima. Relaxar confinamento, symlink ou sensível não é aceito sem justificativa de ameaça escrita.
5. Texto em português do Brasil, sem travessão. Nada de segredo real em código, teste ou documento.
6. Pull request pequeno, com o motivo, o teste e o impacto no modelo de ameaças.

## Mensagens de commit

Conventional Commits em português: `feat:`, `fix:`, `docs:`,
`test:`, `refactor:`, `chore:` e `perf:`, com escopo quando ajudar,
por exemplo `fix(interface): foco visível no botão principal`.
Mudança que quebra compatibilidade marca `!` e explica no corpo.
Refatoração de comportamento existente nasce protegida por teste de
caracterização que fixa o comportamento atual antes da mudança.

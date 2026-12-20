# Auditoria especializada: AUD-01 a AUD-09 (baseline A98 a A106)

Nascimento em 20/12/2026. Cada auditor com veredito PASSA ou N/A por superfície inexistente justificada. Auditor que reprova corrige na mesma passada e reverifica, nunca só informa.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design e personalidade | PASSA | Identidade cerca de tábuas ameixa, violeta e magenta sobre lilás, título mono, tokens em `docs/styles.css`, `docs/DESIGN.md` |
| AUD-02 Layout visual | PASSA | Screenshots desktop 1440x900, tablet 768x1024 e mobile 390x844 olhados, zero sobreposição, corte ou overflow, baselines versionadas |
| AUD-03 UX e navegação | PASSA | Tarefa principal é testar a cerca: presets de fuga em um toque, formulário curto, veredito com passos na ordem do servidor |
| AUD-04 Acessibilidade e performance visual | PASSA | Axe zero critical e serious, foco visível, alvo de toque de 44px, aria-live no veredito, orçamento de bytes medido |
| AUD-05 Front-end | PASSA | Sem innerHTML, texto por textContent, estados completos, console zero, interface abaixo de 500 linhas por arquivo |
| AUD-06 Back-end | PASSA | Confinamento só no servidor: forma, canonicalização, symlink, descritor, sensível e tetos, suíte de fuga e TOCTOU nomeados |
| AUD-07 Full-stack | PASSA | E2E MCP real por stdio, simulador com as mesmas recusas, base sincronizada entre pacote e demonstração |
| AUD-08 Arsenal e referências | PASSA | Tabela referência, decisão e evidência em `docs/ARSENAL-2026-12-20.md` |
| AUD-09 Cético independente | PASSA | Segunda verificação tentando desprovar cada PASSA: fugas novas tentadas contra a cerca, screenshots olhados, CI do HEAD ao vivo |

## Passada cética independente: 20/12/2026

Tentativas de desprova: subida em componente do meio, absoluto, codificado, reservado com extensão, sensível dentro, symlink para fora e para dentro, troca por symlink após a checagem, sem raiz configurada. Todas recusadas pelos testes nomeados na matriz. Divergência aberta: nenhuma conhecida no nascimento.

## Correção 2026-12-20 (AUD-04, classe F96)

- HEAD base auditado: `6661b60554eab341b194b1ed43de8cbcb6804518`.
- Erro provado na página viva pela auditoria especializada de 20/12/2026
  05:30: axe serious `scrollable-region-focusable` (1 nó) no mobile-390.
  O bloco `pre` de "Como usar" rola na horizontal (`overflow-x: auto`),
  mas não era focável por teclado, então o fim do comando ficava
  inalcançável para quem navega só com teclado.
- Correção na causa, sem exceção de regra do axe: o `pre` virou região
  rolável focável e nomeada (`tabindex="0"`, `role="region"`,
  `aria-label="Comando de partida do servidor, região rolável"`), com
  foco visível pelo `:focus-visible` de `docs/a11y-elevacao.css`.
- Regressão nomeada pelo erro:
  `tests/test_regressao_scrollable_region_focusable_2026_12_20.py`.
- Re-verificação servindo `docs/` localmente nos 3 tamanhos (desktop
  1440, tablet 768, mobile 390): axe zero violações, console zero,
  overflow horizontal zero, screenshots olhados sem sobreposição, corte
  ou fora de card. No mobile-390 o `pre` segue rolável (scrollWidth 422 >
  clientWidth 306), recebe foco e rola com a seta do teclado
  (scrollLeft 0 para 40). Suíte local completa verde.
- Vereditos AUD-01 a AUD-09 (baseline A98 a A106) mantidos PASSA, com
  AUD-04 re-provado depois da correção e AUD-09 refeito sobre a
  evidência nova.

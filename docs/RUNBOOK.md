# Runbook de operacao: pasta-sem-fuga-mcp

Superficie operada: servidor MCP local por stdio, entrada
python -m pasta_sem_fuga_mcp ou comando pasta-sem-fuga-mcp, e
demonstracao estatica no GitHub Pages
(https://manoelvictord.github.io/pasta-sem-fuga-mcp/). As raizes
autorizadas vivem so na configuracao do dono. Ferramentas em
src/pasta_sem_fuga_mcp/tools.py: listar, ler, buscar, verificar,
consultar_valor_publico, explicar_caso, saude e consultar_auditoria.
O confinamento fica em src/pasta_sem_fuga_mcp/confinamento.py: caminho
relativo canonicalizado, symlink resolvido antes da conferencia e
nunca seguido. A auditoria registra sem conteudo de arquivo, com
caminho opcional na variavel PASTA_SEM_FUGA_AUDITORIA. O caso de
referencia e o CVE-2026-150238, em src/pasta_sem_fuga_mcp/data/caso.json.

## Sintomas

- Leitura ou listagem fora da raiz autorizada retornando conteudo.
  Trate como critico e pare o servidor no cliente MCP na hora.
- Symlink legitimo dentro da raiz sendo recusado, ou arquivo comum
  dentro do teto recusado como fuga.
- Ferramenta saude acusando raiz nao configurada ou base do caso
  vencida, e o workflow de frescor falhando.
- Auditoria contendo trecho de arquivo lido. Auditoria e sem conteudo
  por desenho, entao isso e vazamento.
- Demonstracao fora do ar, ou mostrando caso diferente do pacote.

## Diagnostico com comandos do repo

```bash
python3 -m pip install -e ".[dev]"
python -c "import pasta_sem_fuga_mcp"
python scripts/check_frescor.py
python scripts/check_data.py
python scripts/taxa_de_queima.py --help
python -m pytest -q
curl -I https://manoelvictord.github.io/pasta-sem-fuga-mcp/
```

- Fuga suspeita: reproduza somente com pasta de teste descartavel e
  symlink apontando para fora dela. Nunca teste fuga contra pasta real
  com dado pessoal para provar o defeito.
- Recusa indevida: confira com a ferramenta verificar o caminho
  relativo exato e a raiz configurada. Caminho absoluto vindo do
  agente e recusado por desenho, nao e defeito.
- Sinais no ar: workflow de uptime de hora em hora abre issue de
  alerta e a issue so fecha com recuperacao verificada, nunca por
  silencio. Na interface, window.__observabilidadeUi guarda erros,
  quadros longos e Core Web Vitals do aparelho, sem enviar nada para
  fora. Painel de operacao: aba Actions, issue de alerta do uptime e
  pagina de releases. Custo de observabilidade zero e declarado:
  GitHub Actions, GitHub Pages e o registro local da interface.

## Mitigacao

- Fuga confirmada: desligue o servidor no cliente MCP, preserve o
  arquivo de auditoria sem editar, siga INCIDENT-RESPONSE.md e so
  volte com correcao em confinamento.py mais teste de regressao com
  symlink, caminho com .. e caminho absoluto.
- Raiz errada na configuracao do dono: corrija a configuracao e
  reinicie o servidor. Raiz nao muda por pedido do agente em tempo de
  execucao, e nenhuma ferramenta aceita raiz nova.
- Base do caso vencida: atualize com python scripts/update_caso.py,
  confira fonte e validade, rode python scripts/sync_demo_data.py e
  publique pacote e demonstracao juntos.
- Auditoria com conteudo: pare de compartilhar o arquivo, trate como
  dado exposto e corrija src/pasta_sem_fuga_mcp/auditoria.py com teste
  provando registro sem conteudo.

## Rollback

Servidor local sem migracao e sem estado externo: voltar e instalar a
versao anterior do pacote ou do commit e subir de novo, com as mesmas
raizes autorizadas. Demonstracao volta com o commit anterior no
Pages, e a base do caso volta junto, com a validade dela, conforme
docs/ROLLBACK.md. Rollback nunca reabre leitura que a versao nova
passou a recusar por seguranca: se a recusa e a correcao, ela fica.

## Subida e verificacao de saude

Saude exige pytest verde e os scripts de frescor e dados passando,
ferramenta saude respondendo com raizes e validade, leitura legitima
dentro da raiz de teste funcionando, symlink para fora recusado e
demonstracao em HTTP 200 com console silencioso. Atestacao de release
se confere com scripts/verificar-atestacao.sh.

## Limiares do SLO

docs/SLO.md fixa veredito da cerca e leitura legitima com alvo p95
abaixo de 300 ms em conferencia local sem rede, e demonstracao com
objetivo de 99% das verificacoes horarias no mes, orcamento de erro
de 1%. Alerta por taxa de queima em janelas multiplas, calculado por
scripts/taxa_de_queima.py: queima de 6 ou mais em 24 h com 1 h e
incidente na mesma passada; 3 ou mais em 72 h com 6 h e correcao
priorizada; 1 ou mais em 30 dias com 72 h revisa o orcamento. A
janela longa prova o gasto relevante e a curta prova que ele continua.
Fuga de leitura nao entra nessa conta: e incidente de seguranca
imediato, mesmo com uptime perfeito.

## Metricas por tipo de superficie

Servidor local por stdio nao tem rota nem fila: metrica de servidor
em rede seria inventada. Valem uptime da demonstracao, CI do HEAD,
Core Web Vitals locais e a auditoria sem conteudo. Tracing distribuido
e superficie inexistente sem servico proprio em rede.

## Escalacao e contato

Dono: ManoelVictorD. Recusa indevida ou duvida de uso entra por issue
com o template do repo (SUPPORT.md), sem caminho real nem conteudo de
arquivo no relato. Suspeita de leitura indevida segue o relato privado
do SECURITY.md e INCIDENT-RESPONSE.md. Pos-incidente sem culpa: linha
do tempo, impacto, causa raiz, o que a deteccao pegou e o que nao
pegou, correcao com dono e prazo, e a licao virando teste.

# Produto

Para quem conecta o agente aos arquivos do projeto via MCP e quer a pasta autorizada respeitada por construção, sem confiar no `validatePath()` da biblioteca. Dor real: path traversal no servidor MCP de arquivos deixa o agente ler fora da pasta, como no CVE-2026-150238 publicado em 17/12/2026. Diferente de servidor de transporte e de consulta: este é o confinamento do disco, somente leitura.

## Produto, persona e métricas (ESP-01)

Jobs-to-be-done (JTBD): Quando o agente lê arquivos pela ferramenta, quero a pasta autorizada respeitada por construção, para nenhum caminho escapar da cerca.

Métrica North Star: Leituras legítimas dentro da raiz atendidas com auditoria sem conteúdo.

Métrica de guarda: Caminho fora da raiz, symlink e arquivo sensível são sempre recusados, sem escrita nem rede.

Critério de aceite: fluxo principal funciona como documentado, com estados de erro claros, acessível por teclado com foco visível e movimento reduzido, e regressão coberta por teste automatizado no CI.

## ESP-01 Produto: práticas vigentes (passada de 26/12/2026)

Registro de produto sem número inventado: hipótese aparece como hipótese, sem amostra, usuário ou métrica afirmada. Medição é local quando existir, sem telemetria de terceiros afirmada.

### Feature toggles com ciclo de vida

Fonte: Hodgson e Fowler, Feature Toggles. Todo toggle admitido tem tipo, dono, prazo ou condição de remoção e teste nos dois estados; experimento só liga com hipótese e métrica de guarda registradas antes.

| Toggle | Tipo | Dono | Remoção | Teste nos dois estados |
|---|---|---|---|---|
| auditoria opcional em PASTA_SEM_FUGA_AUDITORIA com permissão 0600 | ops | mantenedor | sem remoção, é a prova sem conteúdo revisada a cada formato | com auditoria registra decisão e sem auditoria lê igual |
| raízes repetíveis em PASTA_SEM_FUGA_RAIZES ou argumento do dono | permissão | mantenedor | remover uma forma se ela permitir raiz escolhida por quem chama | quem chama nunca escolhe a raiz nas duas formas |

### Árvore de oportunidade e solução (OST)

North Star (definição registrada, sem telemetria afirmada): leituras legítimas dentro da raiz autorizada atendidas com auditoria sem conteúdo, e toda fuga recusada por construção. Definição registrada sem telemetria coletada hoje; medição local, sem inventar dado.

Oportunidades a partir da dor real:
- validatePath falho deixa o agente sair da pasta autorizada
- symlink trocado entre checagem e leitura escapa da cerca
- arquivo sensível dentro da pasta vaza mesmo sem fuga
- auditoria com caminho em claro vira mapa da máquina

Soluções comparadas:

| Solução | Decisão | Motivo |
|---|---|---|
| cerca por construção com canonicalização, O_NOFOLLOW e somente leitura | adotada | fuga falha fechada, inclusive na corrida TOCTOU |
| conferir o caminho como texto e abrir depois | descartada | é a janela que o CVE explorou |
| servidor de arquivos com escrita e rede | descartada | amplia o dano além da leitura confinada |

Hipótese e teste de suposição com limiar antes de construir: cerca por construção com recusa explicada faz o dono conectar o agente sem confiar na biblioteca. Teste: caminho fora da raiz, symlink e arquivo sensível de exemplo; limiar hipotético de recusa nos três sem ler conteúdo. Sem amostra coletada.

### Kano (hipótese, sem amostra)

Classificação hipotética com 2 itens por classe nas classes obrigatória, desempenho, atrativa, indiferente e reversa, sem questionário aplicado e sem coeficiente inventado. Regra de decisão: obrigatória incompleta reprova lançamento; indiferente e reversa só permanecem ou são recusadas com a justificativa registrada.

| Funcionalidade | Classe Kano | Justificativa |
|---|---|---|
| raiz só na configuração do dono, nunca de quem chama | obrigatória | quem chama escolher a raiz anula a cerca |
| somente leitura, sem escrita, comando ou rede | obrigatória | escrever amplia o dano sem necessidade |
| sensível recusado mesmo dentro da raiz | desempenho | .env dentro da pasta continua segredo |
| symlink nunca seguido, nem para dentro | desempenho | seguir link reabre a fuga |
| auditoria com hash do caminho, sem conteúdo | atrativa | prova sem virar mapa da máquina |
| tetos de bytes, arquivos e achados declarados | atrativa | leitura grande não estoura o agente |
| tema visual da demonstração da cerca | indiferente | não confina arquivo; justificativa registrada |
| estatística decorativa de leituras | indiferente | ajuda pouco; mantida só com custo baixo |
| permitir raiz do sistema de arquivos | reversa | anula o confinamento; recusada |
| executar comando pedido pelo conteúdo lido | reversa | conteúdo é dado, nunca instrução; recusado |

### CD3: custo de atraso dividido pela duração

Custo de atraso por semana em ordem de grandeza declarada como estimativa de produto, unidade relativa de 1 a 10, sem dado financeiro medido. Duração até resultado utilizável em semanas. Fila ordenada da maior para a menor razão; dependência obrigatória e item de data fixa não são substituídos pela razão.

| Item candidato | Custo de atraso por semana (estimativa) | Duração até utilizável (semanas) | CD3 |
|---|---:|---:|---:|
| guia de configuração de raiz por cliente MCP com exemplo conferido | 9 | 1 | 9,00 |
| caso de referência atualizado antes da validade da base | 8 | 1 | 8,00 |
| mensagens de recusa por motivo em linguagem simples | 6 | 2 | 3,00 |
| busca de texto com tetos explicados no retorno | 5 | 2 | 2,50 |
| relatório local de saúde do confinamento | 4 | 2 | 2,00 |

### Pré-mortem

Premissa: daqui a um ano o produto fracassou de forma espetacular e pública. Causas plausíveis específicas, cada uma convertida em mitigação, sinal de alerta precoce ou decisão registrada, com dono:

- Causa: nova técnica de travessia escapa da forma recusada. Resposta: sinal precoce: casos por forma na suíte e fuzz; decisão: forma nova entra recusada com teste; dono: mantenedor.
- Causa: corrida TOCTOU troca componente por symlink na leitura. Resposta: mitigação: abertura componente a componente com O_NOFOLLOW; dono: mantenedor.
- Causa: dono autoriza raiz larga demais e expõe segredo. Resposta: mitigação: raiz do sistema recusada e sensível recusado dentro; dono: mantenedor.
- Causa: auditoria vaza caminho ou conteúdo. Resposta: mitigação: só hash do caminho e bytes, arquivo 0600 sem seguir link; dono: mantenedor.
- Causa: base do caso de referência vence e o exemplo fica velho. Resposta: sinal precoce: validade declarada da base; decisão: atualizar fonte e data; dono: mantenedor.

### Mapeamento de suposições

Cada crença classificada em desejabilidade, viabilidade ou factibilidade e posicionada por importância e evidência observável. O quadrante importante e sem evidência é testado primeiro; opinião sem observação conta como ausência de evidência.

| Suposição | Tipo | Importância | Evidência | Teste do quadrante importante sem evidência | Decisão registrada |
|---|---|---|---|---|---|
| dono quer cerca por construção, não promessa da biblioteca | desejabilidade | alta | baixa | tentar fuga de exemplo e ler a recusa | perseverar se a recusa convencer; reforçar explicação se não |
| somente leitura basta para o trabalho do agente no projeto | desejabilidade | alta | baixa | tarefa de leitura e busca dentro da raiz | perseverar; não abrir escrita sem necessidade provada |
| canonicalização mais O_NOFOLLOW fecham a travessia conhecida | viabilidade | alta | média | suíte de formas de fuga e corrida TOCTOU | perseverar; forma nova entra com teste |
| tetos declarados não atrapalham a leitura legítima | viabilidade | média | baixa | ler arquivo no limite e acima dele | perseverar; ajustar teto com evidência |
| auditoria sem conteúdo basta para confiar | desejabilidade | média | baixa | conferir auditoria de exemplo sem caminho em claro | perseverar; detalhar motivo se faltar |
| configurar raiz é simples nos clientes citados | factibilidade | média | baixa | seguir o guia em cliente limpo | pivotar o guia se a configuração travar |

### Mapa de impacto

Objetivo mensurável no centro, atores que podem ajudar ou bloquear, impacto como mudança de comportamento observável, entregável ligado a impacto nomeado e suposição testável, sem entrega órfã. Fonte: Gojko Adzic, Impact Mapping. Replanejamento registrado quando o impacto for atingido ou a entrega não mover o comportamento.

Objetivo: leituras legítimas dentro da raiz autorizada atendidas com auditoria sem conteúdo, e toda fuga recusada por construção.

| Ator | Impacto (comportamento observável) | Entregável | Suposição testável |
|---|---|---|---|
| dono do projeto | autoriza só a pasta do projeto e confere a recusa de fuga | guia de raiz por cliente | configurar é curto e a cerca convence |
| agente de IA | lê dentro da raiz e trata conteúdo como dado | ferramentas somente leitura com tetos | a recusa clara não trava o trabalho legítimo |
| quem audita | confere decisões sem ver caminho nem conteúdo | auditoria com hash do caminho | metadado basta para a prova |
| mantenedor | adiciona forma de fuga sempre com teste de recusa | caso por forma na suíte | o ciclo forma mais teste é curto |

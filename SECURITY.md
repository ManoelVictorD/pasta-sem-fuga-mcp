# Política de Segurança: pasta-sem-fuga-mcp

## Reportar vulnerabilidade

Use o relato privado do GitHub: https://github.com/ManoelVictorD/pasta-sem-fuga-mcp/security/advisories/new

Não abra issue pública com detalhe explorável antes da correção. Descreva o caminho de reprodução, a versão e o impacto. Resposta inicial em até 7 dias.

## Escopo e desenho

Servidor MCP local: stdio sem rede por padrão, HTTP somente loopback com Host, Origin e token conferidos, CORS negado, teto de corpo e timeout. Token do dono só por variável de ambiente, nunca em log, auditoria ou resposta. Modelo completo em `THREAT-MODEL.md` e resposta a incidente em `INCIDENT-RESPONSE.md`.

## Versões suportadas

A versão mais recente publicada a partir da branch main recebe correção. Versão antiga não recebe backport.

## Análise de causa raiz de vulnerabilidade (A196, ESP-12)

Registro vivo no padrão SSDF RV.3 (NIST SP 800-218): vulnerabilidade
confirmada ganha causa registrada além do sintoma, causas são
relidas ao longo do tempo em busca de padrão, o restante do
software é revisado em busca de semelhante da mesma classe com
correção proativa e o processo muda quando a causa puder voltar.

Caso já confirmado neste repositório: dependência de desenvolvimento vulnerável removida (Pillow, CVE-2026-137940, commit 22e753c). Causa raiz registrada:
a regressão visual dependia de biblioteca de imagem com superfície grande só para decodificar PNG, e a atualização não acompanhou o ritmo do aviso. Varredura de semelhantes feita a partir dele: as demais dependências de desenvolvimento foram relidas por necessidade real e superfície, e o decodificador passou a ser da biblioteca padrão.
Mudança de processo para a causa não voltar: dependência nova de desenvolvimento entra com justificativa de superfície e alternativa da biblioteca padrão considerada; aviso de CVE em dependência gera registro de causa aqui, não só bump de versão. Toda
correção nova de vulnerabilidade entra neste registro no mesmo
commit da correção, com classe, causa, alcance da varredura e
teste de regressão nomeado; correção sem causa registrada não
fecha o caso.

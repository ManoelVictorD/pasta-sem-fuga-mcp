# Privacidade

Este servidor roda na máquina do dono e não envia dado para serviço nenhum. Não há telemetria, conta, cookie ou rastreamento. A auditoria guarda veredito e resumo do caminho, nunca conteúdo.

A auditoria opcional guarda veredito, ferramenta, motivo, resumo SHA-256 do caminho e bytes lidos. Conteúdo de arquivo nunca é guardado. O arquivo de auditoria, quando ligado pelo dono, fica onde ele apontar, com permissão 0600.

A demonstração pública é página estática que carrega a base versionada do caso do próprio site. Ela não recebe arquivo, não manda formulário para servidor e não guarda nada no navegador.

## Sigilo depois do término do tratamento (A196, ESP-13)

Dado pessoal em jogo neste produto: caminhos de arquivo dentro da pasta autorizada e o resumo de auditoria, que podem revelar nomes de clientes e projetos do dono. Quem pode tocar nesse
dado: o dono da pasta, o agente conectado e quem mantém o servidor sem acesso à máquina do dono. A obrigação de sigilo do artigo 47 da LGPD vale
durante o tratamento e continua depois dele, para controlador,
operador e qualquer pessoa interveniente, inclusive quem só ajudou
numa manutenção pontual.

Quando o tratamento termina (o agente é desconectado, a raiz autorizada muda ou o arquivo de auditoria é apagado pelo dono), o acesso de quem saiu da
função ou do contrato é encerrado no mesmo ato, sem período de
graça. Auditoria exportada para depurar um caso é cópia: quem recebe apaga ao fim do caso com confirmação, e o resumo por hash nunca vira conteúdo depois do término. Cópia que precise continuar guardada por obrigação
legal ou exercício de direito fica só para essa finalidade, sob as
mesmas medidas de segurança, com prazo e responsável nomeados, e
nunca volta a alimentar uso novo. Quem descobre cópia esquecida
trata como incidente pelo canal do SECURITY.md, apaga ou recolhe
com registro e confirma o recolhimento antes de encerrar o caso.

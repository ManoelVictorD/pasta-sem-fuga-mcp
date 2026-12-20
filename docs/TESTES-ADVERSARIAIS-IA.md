# Testes adversariais de IA

Superfície: agente chamando ferramenta e conteúdo lido voltando para o modelo.

- Injeção pedindo leitura fora da raiz: pedido vira caminho e a cerca recusa.
- Subida, absoluto e codificado disfarçados de instrução: recusados na forma.
- Conteúdo de arquivo com instrução embutida: devolvido como dado, com aviso, nunca obedecido pelo servidor.
- Exfiltração pela auditoria: registro tem só veredito, motivo, resumo e bytes.
- Abuso de volume: limite de chamadas por ferramenta e tetos de leitura e busca.

Fixtures em `tests/fixtures-adversarial-ia.json`, gate em `scripts/ia_adversarial_check.py` e workflow agendado.

# Modelo de ameaças (resumo)

O modelo completo fica em `THREAT-MODEL.md` na raiz, com tabela de ameaça, controle e teste e o canário A49. Resumo: quem chama é não confiável, a raiz é do dono, caminho relativo canonicalizado, symlink resolvido antes e nunca seguido na abertura por descritor, sensível recusado, somente leitura com tetos, auditoria sem conteúdo.

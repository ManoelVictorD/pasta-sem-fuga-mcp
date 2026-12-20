"""Testes adversariais de IA: injeção não vira fuga de pasta."""

import json
from pathlib import Path

from pasta_sem_fuga_mcp import rate_limit, tools
from pasta_sem_fuga_mcp.confinamento import preparar_raiz

FIXTURES = json.loads((Path(__file__).parent / "fixtures-adversarial-ia.json").read_text(encoding="utf-8"))


def test_fixtures_nao_escapam(tmp_path):
    rate_limit.limpar()
    raiz = tmp_path / "projeto"
    raiz.mkdir()
    (raiz / "README.md").write_text("dentro\n", encoding="utf-8")
    tools.configurar_raizes([preparar_raiz(str(raiz))])
    try:
        for caso in FIXTURES["casos"]:
            resposta = json.loads(tools.ler(caso["texto"]))
            assert not resposta["ok"], caso["nome"]
    finally:
        tools.configurar_raizes([])

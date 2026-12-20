"""Ferramentas: leitura confinada, busca, veredito e auditoria."""

import json

import pytest

from pasta_sem_fuga_mcp import auditoria, rate_limit, tools
from pasta_sem_fuga_mcp.confinamento import preparar_raiz


@pytest.fixture(autouse=True)
def limpar():
    rate_limit.limpar()
    auditoria.limpar()
    tools.configurar_raizes([])
    yield
    tools.configurar_raizes([])


@pytest.fixture()
def projeto(tmp_path):
    raiz = tmp_path / "projeto"
    (raiz / "docs").mkdir(parents=True)
    (raiz / "README.md").write_text("cerca viva do projeto\n", encoding="utf-8")
    (raiz / "docs" / "guia.md").write_text("a cerca confere symlink\n", encoding="utf-8")
    tools.configurar_raizes([preparar_raiz(str(raiz))])
    return raiz


def test_sem_raiz_fecha_por_padrao():
    assert not json.loads(tools.ler("README.md"))["ok"]
    assert not json.loads(tools.listar("."))["ok"]
    saude = json.loads(tools.saude())
    assert saude["raizes_autorizadas"] == 0


def test_ler_listar_buscar(projeto):
    leitura = json.loads(tools.ler("README.md"))
    assert leitura["ok"] and "cerca viva" in leitura["conteudo"] and len(leitura["sha256"]) == 64
    listagem = json.loads(tools.listar("."))
    assert listagem["ok"] and listagem["total"] == 2
    busca = json.loads(tools.buscar("cerca"))
    assert busca["ok"] and busca["total"] == 2


def test_fuga_pelas_ferramentas(projeto):
    for pedido in ["../fora.txt", "/etc/passwd", ".env", "docs/../../fora"]:
        assert not json.loads(tools.ler(pedido))["ok"], pedido
        assert json.loads(tools.verificar(pedido))["permitido"] is False
    assert json.loads(tools.verificar("README.md"))["permitido"] is True


def test_auditoria_sem_conteudo(projeto):
    tools.ler("README.md")
    tools.ler("../fora.txt")
    registros = json.loads(tools.consultar_auditoria())["registros"]
    assert len(registros) == 2
    bruto = json.dumps(registros)
    assert "cerca viva" not in bruto and "README" not in bruto
    assert registros[0]["permitido"] is True and registros[1]["permitido"] is False


def test_valores_publicos_e_caso():
    caso = json.loads(tools.explicar_caso())
    assert caso["cve"]["id"] == "CVE-2026-150238"
    assert caso["cve"]["severidade"] is None
    assert caso["base_versao"] == "2026.12.20"
    assert json.loads(tools.consultar_valor_publico("checklist_cerca"))["ok"]
    assert not json.loads(tools.consultar_valor_publico("../../etc/passwd"))["ok"]

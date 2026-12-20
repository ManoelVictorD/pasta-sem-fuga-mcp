"""Cobertura das bordas: servidor, auditoria em arquivo, limites."""

import json
import os
import stat

import pytest

from pasta_sem_fuga_mcp import auditoria, rate_limit, server, tools
from pasta_sem_fuga_mcp.confinamento import FugaRecusada, preparar_raiz, raizes_do_ambiente
from pasta_sem_fuga_mcp.sanitize import validar_texto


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
    raiz.mkdir()
    (raiz / "README.md").write_text("cerca\n", encoding="utf-8")
    (raiz / "binario.bin").write_bytes(b"\xff\xfe\x00")
    tools.configurar_raizes([preparar_raiz(str(raiz))])
    return raiz


def test_ferramentas_do_servidor(projeto):
    assert json.loads(server.listar_pasta("."))["ok"]
    assert json.loads(server.ler_arquivo("README.md"))["ok"]
    assert json.loads(server.buscar_texto("cerca"))["ok"]
    assert json.loads(server.verificar_caminho("../fora"))["permitido"] is False
    assert json.loads(server.consultar_valor_publico("recusas"))["ok"]
    assert json.loads(server.explicar_caso())["ok"]
    assert json.loads(server.saude_confinamento())["ok"]
    assert json.loads(server.consultar_auditoria(5))["ok"]


def test_configurar_por_argumento_e_ambiente(projeto, monkeypatch):
    assert len(server.configurar([str(projeto)])) == 1
    monkeypatch.setenv("PASTA_SEM_FUGA_RAIZES", str(projeto))
    assert len(raizes_do_ambiente()) == 1
    monkeypatch.setenv("PASTA_SEM_FUGA_RAIZES", "")
    assert raizes_do_ambiente() == []
    assert server.configurar([]) == []


def test_auditoria_em_arquivo_0600(tmp_path, monkeypatch):
    destino = tmp_path / "auditoria.log"
    monkeypatch.setenv("PASTA_SEM_FUGA_AUDITORIA", str(destino))
    auditoria.registrar(permitido=True, ferramenta="ler_arquivo", motivo="ok", caminho="README.md", bytes_lidos=6)
    assert stat.S_IMODE(os.stat(destino).st_mode) == 0o600
    assert "README" not in destino.read_text(encoding="utf-8")
    with pytest.raises(ValueError):
        auditoria.ultimos(0)


def test_limite_de_chamadas_e_texto():
    for _ in range(120):
        assert rate_limit.permitir("x", agora=1000.0)
    assert not rate_limit.permitir("x", agora=1000.0)
    assert rate_limit.permitir("x", agora=1061.0)
    with pytest.raises(ValueError):
        validar_texto("a" * 501)
    with pytest.raises(ValueError):
        validar_texto("invisível\u200b")
    with pytest.raises(ValueError):
        validar_texto(123)  # type: ignore[arg-type]


def test_bordas_das_ferramentas(projeto):
    assert not json.loads(tools.ler("binario.bin"))["ok"]
    assert not json.loads(tools.ler("README.md", raiz=9))["ok"]
    assert not json.loads(tools.buscar("x"))["ok"]
    assert not json.loads(tools.consultar_auditoria(0))["ok"]
    assert json.loads(tools.saude())["raizes_autorizadas"] == 1


def test_raiz_arquivo_e_nul(tmp_path):
    arquivo = tmp_path / "arquivo.txt"
    arquivo.write_text("x", encoding="utf-8")
    with pytest.raises(FugaRecusada):
        preparar_raiz(str(arquivo))
    with pytest.raises(FugaRecusada):
        preparar_raiz("")

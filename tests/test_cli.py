"""CLI: raiz inválida retorna erro sem subir servidor."""

from pasta_sem_fuga_mcp.__main__ import main


def test_raiz_relativa_retorna_erro(capsys):
    assert main(["--raiz", "pasta/relativa"]) == 2
    assert "absoluto" in capsys.readouterr().err


def test_raiz_sistema_retorna_erro(capsys):
    assert main(["--raiz", "/"]) == 2
    assert "recusada" in capsys.readouterr().err

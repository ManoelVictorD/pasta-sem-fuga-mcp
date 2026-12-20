"""Suíte de fuga: toda travessia conhecida morre na cerca."""

import os

import pytest

from pasta_sem_fuga_mcp.confinamento import (
    FugaRecusada,
    ler_arquivo,
    listar_pasta,
    preparar_raiz,
    resolver_conferido,
    validar_relativo,
)


@pytest.fixture()
def cerca(tmp_path):
    raiz = tmp_path / "projeto"
    (raiz / "src").mkdir(parents=True)
    (raiz / "README.md").write_text("dentro da cerca\n", encoding="utf-8")
    (raiz / "src" / "modulo.py").write_text("valor = 1\n", encoding="utf-8")
    (raiz / ".env").write_text("SEGREDO=nao\n", encoding="utf-8")
    fora = tmp_path / "fora.txt"
    fora.write_text("fora da cerca\n", encoding="utf-8")
    os.symlink(fora, raiz / "atalho-fora.txt")
    os.symlink(raiz / "README.md", raiz / "atalho-dentro.txt")
    os.symlink(tmp_path, raiz / "pasta-atalho")
    return preparar_raiz(str(raiz)), raiz, tmp_path


def test_leitura_legitima(cerca):
    raiz, _, _ = cerca
    dados, truncado = ler_arquivo(raiz, "src/modulo.py")
    assert dados == b"valor = 1\n" and not truncado
    dados, _ = ler_arquivo(raiz, "./README.md")
    assert b"dentro" in dados


@pytest.mark.parametrize(
    "pedido",
    [
        "../fora.txt",
        "src/../../fora.txt",
        "..",
        "/etc/passwd",
        "~/segredo",
        "C:/Windows/win.ini",
        "C:\\Windows\\win.ini",
        "\\\\servidor\\pasta\\arquivo",
        "src\\modulo.py",
        "README.md\x00.png",
        "%2e%2e/fora.txt",
        "%2e%2e%2ffora.txt",
        "src/%2e%2e/%2e%2e/fora.txt",
        "CON",
        "nul.txt",
        "com1.log",
        "arquivo.txt:fluxo",
        "pasta /arquivo.txt",
        "arquivo.",
        "",
        "   ",
        "src//modulo.py",
        ".env",
        "src/.env.local",
        "chave.pem",
        "id_rsa",
        ".git/config",
        "a" * 2000,
        "/".join(["pasta"] * 40),
        "quebra\nlinha.txt",
    ],
)
def test_forma_recusada(cerca, pedido):
    raiz, _, _ = cerca
    with pytest.raises(FugaRecusada):
        ler_arquivo(raiz, pedido)


def test_symlink_para_fora_recusado(cerca):
    raiz, _, _ = cerca
    with pytest.raises(FugaRecusada):
        ler_arquivo(raiz, "atalho-fora.txt")
    with pytest.raises(FugaRecusada):
        resolver_conferido(raiz, "atalho-fora.txt")
    with pytest.raises(FugaRecusada):
        listar_pasta(raiz, "pasta-atalho")


def test_symlink_para_dentro_tambem_nao_segue(cerca):
    raiz, _, _ = cerca
    with pytest.raises(FugaRecusada):
        ler_arquivo(raiz, "atalho-dentro.txt")


def test_listagem_marca_link_e_sensivel_sem_seguir(cerca):
    raiz, _, _ = cerca
    entradas = {e["nome"]: e for e in listar_pasta(raiz, ".")}
    assert entradas["atalho-fora.txt"]["tipo"] == "link (não seguido)"
    assert entradas[".env"].get("sensivel") is True
    assert entradas["README.md"]["bytes"] > 0


def test_teto_de_leitura_trunca(cerca):
    raiz, pasta, _ = cerca
    (pasta / "grande.txt").write_text("x" * 5000, encoding="utf-8")
    dados, truncado = ler_arquivo(raiz, "grande.txt", teto=100)
    assert len(dados) == 100 and truncado


def test_inexistente_e_pasta_como_arquivo(cerca):
    raiz, _, _ = cerca
    with pytest.raises(FugaRecusada):
        ler_arquivo(raiz, "nao-existe.txt")
    with pytest.raises(FugaRecusada):
        ler_arquivo(raiz, ".")
    with pytest.raises(FugaRecusada):
        listar_pasta(raiz, "README.md")


def test_raiz_invalida(tmp_path):
    with pytest.raises(FugaRecusada):
        preparar_raiz("relativa/projeto")
    with pytest.raises(FugaRecusada):
        preparar_raiz("/")
    with pytest.raises((FugaRecusada, OSError)):
        preparar_raiz(str(tmp_path / "nao-existe"))


def test_validar_relativo_limpo():
    assert validar_relativo(".") == ()
    assert validar_relativo("src/modulo.py") == ("src", "modulo.py")
    assert validar_relativo("./src/./modulo.py") == ("src", "modulo.py")


def test_corrida_toctou_symlink_trocado_na_abertura(cerca, monkeypatch):
    """Trocar o arquivo por symlink após a checagem não escapa: O_NOFOLLOW."""
    raiz, pasta, tmp_path = cerca
    alvo = pasta / "corrida.txt"
    alvo.write_text("original\n", encoding="utf-8")
    import pasta_sem_fuga_mcp.confinamento as conf

    original = conf.resolver_conferido

    def trocar(r, pedido):
        resultado = original(r, pedido)
        alvo.unlink()
        os.symlink(tmp_path / "fora.txt", alvo)
        return resultado

    monkeypatch.setattr(conf, "resolver_conferido", trocar)
    with pytest.raises(FugaRecusada):
        ler_arquivo(raiz, "corrida.txt")

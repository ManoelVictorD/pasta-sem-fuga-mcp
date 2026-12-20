"""Alvo de fuzz da cerca: caminho arbitrário nunca quebra nem escapa.

Uso: python fuzz/fuzz_validate.py (atheris, workflow agendado).
Sem atheris, roda uma passada determinística de fumaça.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from pasta_sem_fuga_mcp.confinamento import FugaRecusada, validar_relativo  # noqa: E402


def exercitar(dados: bytes) -> None:
    texto = dados.decode("utf-8", errors="ignore")[:300]
    try:
        partes = validar_relativo(texto)
    except FugaRecusada:
        return
    assert ".." not in partes
    assert all("/" not in parte and "\\" not in parte for parte in partes)


def main() -> int:
    try:
        import atheris
    except ImportError:
        for amostra in [b"", b"src/modulo.py", b"../.env", b"\x00\xff" * 50, b"/etc/passwd"]:
            exercitar(amostra)
        print("fuzz fumaça OK (atheris ausente neste ambiente)")
        return 0
    atheris.Setup(sys.argv, exercitar)
    atheris.Fuzz()
    return 0


if __name__ == "__main__":
    sys.exit(main())

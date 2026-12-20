"""Entrada de linha de comando: stdio, raízes só do dono."""

from __future__ import annotations

import argparse
import sys

from .confinamento import RAIZES_ENV
from .server import run


def main(argv: list[str] | None = None) -> int:
    analisador = argparse.ArgumentParser(
        prog="pasta-sem-fuga-mcp",
        description="Servidor MCP de arquivos confinado por construção, somente leitura (stdio).",
    )
    analisador.add_argument(
        "--raiz",
        action="append",
        default=[],
        metavar="PASTA",
        help=f"pasta autorizada, repetível; sem ela vale {RAIZES_ENV}; sem nenhuma, leitura fechada",
    )
    argumentos = analisador.parse_args(argv)
    try:
        run(argumentos.raiz or None)
    except (ValueError, OSError) as erro:
        print(f"erro de configuração: {erro}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

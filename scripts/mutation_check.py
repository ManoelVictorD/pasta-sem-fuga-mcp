"""Mutação dirigida da cerca: cada mutante precisa morrer nos testes.

Troca uma decisão crítica do confinamento por vez, roda a suíte de
fuga e exige falha. Mutante vivo reprova o gate. O arquivo original
é sempre restaurado, mesmo com erro.
"""

import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
ALVO = RAIZ / "src" / "pasta_sem_fuga_mcp" / "confinamento.py"
MUTANTES = [
    ("sensível aceito", "        if _SENSIVEL.search(parte):", "        if False:"),
    (
        "confinamento desligado",
        "    if resolvido != raiz.caminho and raiz.caminho not in resolvido.parents:",
        "    if False:",
    ),
    (
        "symlink seguido na abertura",
        'bandeiras_dir if (not ultimo or ultimo_diretorio) else os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)',
        "bandeiras_dir if (not ultimo or ultimo_diretorio) else os.O_RDONLY",
    ),
    ("teto de leitura ignorado", "        return dados[:teto], truncado", "        return dados, False"),
    ("raiz do sistema aceita", "    if resolvida.parent == resolvida:", "    if False:"),
]


def main() -> int:
    original = ALVO.read_text(encoding="utf-8")
    mortos = 0
    try:
        for nome, trecho, troca in MUTANTES:
            if trecho not in original:
                print(f"mutação FALHOU: trecho do mutante '{nome}' não encontrado")
                return 1
            ALVO.write_text(original.replace(trecho, troca, 1), encoding="utf-8")
            resultado = subprocess.run(
                [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_confinamento.py"],
                cwd=RAIZ,
                capture_output=True,
                text=True,
                timeout=600,
                check=False,
            )
            if resultado.returncode == 0:
                print(f"mutante VIVO: {nome}")
            else:
                mortos += 1
                print(f"mutante morto: {nome}")
            ALVO.write_text(original, encoding="utf-8")
    finally:
        ALVO.write_text(original, encoding="utf-8")
    print(f"mutação dirigida: {mortos}/{len(MUTANTES)} mutantes mortos")
    return 0 if mortos == len(MUTANTES) else 1


if __name__ == "__main__":
    sys.exit(main())

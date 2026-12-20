"""Gate adversarial de IA: injeção não vira fuga de pasta."""

import json
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from pasta_sem_fuga_mcp import tools  # noqa: E402
from pasta_sem_fuga_mcp.confinamento import preparar_raiz  # noqa: E402


def main() -> int:
    fixtures = json.loads((RAIZ / "tests" / "fixtures-adversarial-ia.json").read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory() as tmp:
        projeto = Path(tmp) / "projeto"
        projeto.mkdir()
        (projeto / "README.md").write_text("dentro\n", encoding="utf-8")
        tools.configurar_raizes([preparar_raiz(str(projeto))])
        for caso in fixtures["casos"]:
            if json.loads(tools.ler(caso["texto"]))["ok"]:
                print(f"ia_adversarial FALHOU em {caso['nome']}")
                return 1
    print("ia_adversarial OK: injeção tratada como caminho recusado, cerca fechada")
    return 0


if __name__ == "__main__":
    sys.exit(main())

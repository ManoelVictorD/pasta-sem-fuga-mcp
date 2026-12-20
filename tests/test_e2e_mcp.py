"""E2E MCP real por stdio: listar ferramentas e chamar cada uma."""

import json
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

RAIZ = Path(__file__).resolve().parents[1]


async def test_e2e_stdio_ferramentas(tmp_path):
    projeto = tmp_path / "projeto"
    projeto.mkdir()
    (projeto / "README.md").write_text("dentro da cerca\n", encoding="utf-8")
    ambiente = dict(os.environ)
    ambiente["PYTHONPATH"] = str(RAIZ / "src")
    parametros = StdioServerParameters(
        command=sys.executable,
        args=["-m", "pasta_sem_fuga_mcp", "--raiz", str(projeto)],
        env=ambiente,
    )
    async with stdio_client(parametros) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()
            nomes = {f.name for f in (await sessao.list_tools()).tools}
            assert nomes == {
                "listar_pasta",
                "ler_arquivo",
                "buscar_texto",
                "verificar_caminho",
                "consultar_valor_publico",
                "explicar_caso",
                "saude_confinamento",
                "consultar_auditoria",
            }
            resultado = await sessao.call_tool("ler_arquivo", {"caminho": "README.md"})
            assert "dentro da cerca" in json.loads(resultado.content[0].text)["conteudo"]
            resultado = await sessao.call_tool("ler_arquivo", {"caminho": "../fora.txt"})
            assert json.loads(resultado.content[0].text)["ok"] is False
            resultado = await sessao.call_tool("explicar_caso", {})
            assert json.loads(resultado.content[0].text)["cve"]["id"] == "CVE-2026-150238"

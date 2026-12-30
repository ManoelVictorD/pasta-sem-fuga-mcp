"""A196 ESP-14: pares de valores dos argumentos das ferramentas.

Parâmetros que interagem: termo da busca, caminho e índice da raiz
em PedidoBusca; caminho e raiz em PedidoCaminho. Cobertura de pares
medida sobre os domínios declarados, incluindo combinações
inválidas que precisam falhar fechadas.
"""

import pytest
from pydantic import ValidationError

from pasta_sem_fuga_mcp.validation import PedidoBusca, PedidoCaminho


def test_pares_busca_cobertos_e_falha_fechada():
    termos = ["ab", "relatório", "x" * 121]
    caminhos = [".", "docs", "a" * 1025]
    raizes = [0, 15, 16]
    dominios = [termos, caminhos, raizes]
    pares = set()
    for termo in termos:
        for caminho in caminhos:
            for raiz in raizes:
                valores = [termo, caminho, raiz]
                for i in range(3):
                    for j in range(i + 1, 3):
                        pares.add((i, str(valores[i]), j, str(valores[j])))
                valido = len(termo) <= 120 and len(caminho) <= 1024 and raiz <= 15
                if valido:
                    pedido = PedidoBusca(termo=termo, caminho=caminho, raiz=raiz)
                    assert pedido.raiz == raiz
                else:
                    with pytest.raises(ValidationError):
                        PedidoBusca(termo=termo, caminho=caminho, raiz=raiz)
    esperado = sum(
        len(dominios[i]) * len(dominios[j])
        for i in range(3)
        for j in range(i + 1, 3)
    )
    assert len(pares) == esperado


def test_pares_caminho_e_raiz():
    for caminho in [".", "sub/pasta", "b" * 1025]:
        for raiz in [-1, 0, 15]:
            if len(caminho) <= 1024 and raiz >= 0:
                assert PedidoCaminho(caminho=caminho, raiz=raiz).caminho == caminho
            else:
                with pytest.raises(ValidationError):
                    PedidoCaminho(caminho=caminho, raiz=raiz)

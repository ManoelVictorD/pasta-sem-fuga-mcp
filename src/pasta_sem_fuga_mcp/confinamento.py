"""Confinamento de arquivos por construção, somente leitura.

A raiz autorizada vem da configuração do dono (argumento ou ambiente),
nunca de quem chama a ferramenta. Todo caminho pedido é relativo,
canonicalizado e conferido depois da resolução de symlink. A abertura
real caminha componente a componente com descritor de diretório e
O_NOFOLLOW: trocar um componente por symlink entre a checagem e a
leitura (corrida TOCTOU) faz a abertura falhar, não escapar. Link
simbólico nunca é seguido, nem para dentro da raiz. Arquivo sensível
(.env, chave, credencial) é recusado mesmo dentro da raiz.
"""

from __future__ import annotations

import os
import re
import stat
from dataclasses import dataclass
from pathlib import Path

RAIZES_ENV = "PASTA_SEM_FUGA_RAIZES"
AUDITORIA_ENV = "PASTA_SEM_FUGA_AUDITORIA"
TAMANHO_MAXIMO_LEITURA = 262_144
ENTRADAS_MAXIMAS = 500
PROFUNDIDADE_MAXIMA = 32
COMPRIMENTO_MAXIMO = 1_024

_RESERVADOS = {"con", "prn", "aux", "nul"} | {f"com{i}" for i in range(1, 10)} | {f"lpt{i}" for i in range(1, 10)}
_SENSIVEL = re.compile(
    r"(^\.env($|\.)|^\.git$|\.(pem|key|p12|pfx|keystore)$|^id_(rsa|dsa|ecdsa|ed25519)"
    r"|credential|segredo|secret|\.npmrc$|\.pypirc$|^\.aws$|^\.ssh$)",
    re.IGNORECASE,
)
_CODIFICADO = re.compile(r"%(2e|2f|5c|00)", re.IGNORECASE)
_UNIDADE_WINDOWS = re.compile(r"^[a-zA-Z]:")


class FugaRecusada(ValueError):
    """Pedido recusado pelo confinamento, com motivo seguro para mostrar."""


@dataclass(frozen=True)
class Raiz:
    caminho: Path

    @property
    def nome(self) -> str:
        return self.caminho.name or str(self.caminho)


def preparar_raiz(bruta: str) -> Raiz:
    if not bruta or "\x00" in bruta:
        raise FugaRecusada("raiz vazia ou com NUL recusada")
    caminho = Path(bruta).expanduser()
    if not caminho.is_absolute():
        raise FugaRecusada("raiz precisa ser caminho absoluto na configuração do dono")
    resolvida = caminho.resolve(strict=True)
    if not resolvida.is_dir():
        raise FugaRecusada("raiz configurada não é uma pasta")
    if resolvida.parent == resolvida:
        raise FugaRecusada("raiz do sistema de arquivos recusada: autorize uma pasta do projeto")
    return Raiz(resolvida)


def raizes_do_ambiente() -> list[Raiz]:
    bruto = os.environ.get(RAIZES_ENV, "")
    if not bruto.strip():
        return []
    return [preparar_raiz(parte) for parte in bruto.split(os.pathsep) if parte.strip()]


def validar_relativo(pedido: str) -> tuple[str, ...]:
    """Forma do pedido: relativo limpo ou recusa. Não toca o disco."""
    if not isinstance(pedido, str) or not pedido.strip():
        raise FugaRecusada("caminho vazio recusado")
    if len(pedido) > COMPRIMENTO_MAXIMO:
        raise FugaRecusada("caminho acima do teto de caracteres")
    if "\x00" in pedido:
        raise FugaRecusada("NUL no caminho recusado")
    if any(ord(c) < 32 or ord(c) == 127 for c in pedido):
        raise FugaRecusada("caractere de controle no caminho recusado")
    if "\\" in pedido:
        raise FugaRecusada("barra invertida recusada: separador é só a barra comum")
    if pedido.startswith("/") or pedido.startswith("~") or _UNIDADE_WINDOWS.match(pedido):
        raise FugaRecusada("caminho absoluto recusado: peça relativo à raiz autorizada")
    if _CODIFICADO.search(pedido):
        raise FugaRecusada("travessia codificada em percentual recusada")
    partes: list[str] = []
    for parte in pedido.split("/"):
        if parte in ("", "."):
            if parte == "":
                raise FugaRecusada("componente vazio no caminho recusado")
            continue
        if parte == "..":
            raise FugaRecusada("subida de pasta (..) recusada por construção")
        if parte.endswith((" ", ".")):
            raise FugaRecusada("componente terminado em espaço ou ponto recusado")
        if parte.split(".")[0].lower() in _RESERVADOS:
            raise FugaRecusada("nome reservado do Windows recusado")
        if ":" in parte:
            raise FugaRecusada("dois-pontos no componente recusado (fluxo alternativo)")
        if _SENSIVEL.search(parte):
            raise FugaRecusada("nome sensível recusado mesmo dentro da raiz")
        partes.append(parte)
    if len(partes) > PROFUNDIDADE_MAXIMA:
        raise FugaRecusada("profundidade acima do teto recusada")
    return tuple(partes)


def resolver_conferido(raiz: Raiz, pedido: str) -> tuple[tuple[str, ...], Path]:
    """Canonicaliza e resolve symlink antes de conferir o confinamento."""
    partes = validar_relativo(pedido)
    alvo = raiz.caminho.joinpath(*partes) if partes else raiz.caminho
    resolvido = alvo.resolve(strict=False)
    if resolvido != raiz.caminho and raiz.caminho not in resolvido.parents:
        raise FugaRecusada("caminho resolvido fora da raiz autorizada (symlink ou travessia)")
    return partes, resolvido


def _abrir_componentes(raiz: Raiz, partes: tuple[str, ...], ultimo_diretorio: bool) -> int:
    """Abre caminhando com dir_fd e O_NOFOLLOW. Fecha o que abriu em erro."""
    bandeiras_dir = os.O_RDONLY | getattr(os, "O_DIRECTORY", 0) | getattr(os, "O_NOFOLLOW", 0)
    atual = os.open(raiz.caminho, bandeiras_dir)
    try:
        for indice, parte in enumerate(partes):
            ultimo = indice == len(partes) - 1
            bandeiras = (
                bandeiras_dir if (not ultimo or ultimo_diretorio) else os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
            )
            bandeiras |= getattr(os, "O_NONBLOCK", 0) if ultimo and not ultimo_diretorio else 0
            proximo = os.open(parte, bandeiras, dir_fd=atual)
            os.close(atual)
            atual = proximo
        return atual
    except BaseException:
        os.close(atual)
        raise


def _conferir_descritor(raiz: Raiz, descritor: int) -> None:
    """Segunda conferência: o descritor aberto aponta para dentro da raiz."""
    proc = Path(f"/proc/self/fd/{descritor}")
    if proc.exists():
        real = Path(os.readlink(proc))
        if real != raiz.caminho and raiz.caminho not in real.parents:
            raise FugaRecusada("descritor aberto fora da raiz recusado")


def ler_arquivo(raiz: Raiz, pedido: str, teto: int = TAMANHO_MAXIMO_LEITURA) -> tuple[bytes, bool]:
    partes, _ = resolver_conferido(raiz, pedido)
    if not partes:
        raise FugaRecusada("a raiz é pasta: peça um arquivo dentro dela")
    try:
        descritor = _abrir_componentes(raiz, partes, ultimo_diretorio=False)
    except FileNotFoundError as erro:
        raise FugaRecusada("arquivo não encontrado dentro da raiz") from erro
    except NotADirectoryError as erro:
        raise FugaRecusada("componente do caminho não é pasta") from erro
    except OSError as erro:
        raise FugaRecusada("abertura recusada: symlink não é seguido e permissão é conferida no ato") from erro
    try:
        _conferir_descritor(raiz, descritor)
        info = os.fstat(descritor)
        if not stat.S_ISREG(info.st_mode):
            raise FugaRecusada("só arquivo regular é lido: dispositivo, FIFO e socket recusados")
        dados = b""
        while len(dados) <= teto:
            bloco = os.read(descritor, min(65_536, teto + 1 - len(dados)))
            if not bloco:
                break
            dados += bloco
        truncado = len(dados) > teto
        return dados[:teto], truncado
    finally:
        os.close(descritor)


def listar_pasta(raiz: Raiz, pedido: str = ".") -> list[dict[str, object]]:
    partes, _ = resolver_conferido(raiz, pedido)
    try:
        descritor = _abrir_componentes(raiz, partes, ultimo_diretorio=True)
    except (FileNotFoundError, NotADirectoryError) as erro:
        raise FugaRecusada("pasta não encontrada dentro da raiz") from erro
    except OSError as erro:
        raise FugaRecusada("abertura recusada: symlink não é seguido") from erro
    entradas: list[dict[str, object]] = []
    try:
        _conferir_descritor(raiz, descritor)
        with os.scandir(descritor) as varredura:
            for entrada in sorted(varredura, key=lambda e: e.name.lower()):
                if len(entradas) >= ENTRADAS_MAXIMAS:
                    break
                if entrada.is_symlink():
                    tipo = "link (não seguido)"
                elif entrada.is_dir(follow_symlinks=False):
                    tipo = "pasta"
                elif entrada.is_file(follow_symlinks=False):
                    tipo = "arquivo"
                else:
                    tipo = "especial (não lido)"
                item: dict[str, object] = {"nome": entrada.name, "tipo": tipo}
                if tipo == "arquivo":
                    item["bytes"] = entrada.stat(follow_symlinks=False).st_size
                if _SENSIVEL.search(entrada.name):
                    item["sensivel"] = True
                entradas.append(item)
    finally:
        os.close(descritor)
    return entradas

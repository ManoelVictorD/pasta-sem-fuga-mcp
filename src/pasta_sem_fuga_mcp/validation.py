"""Modelos fechados dos argumentos das ferramentas."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field, field_validator

from .sanitize import validar_texto

CHAVES_PUBLICAS = ("caso_cve", "limites_confinamento", "checklist_cerca", "recusas")


class PedidoCaminho(BaseModel):
    model_config = ConfigDict(extra="forbid")

    caminho: str = Field(default=".", max_length=1024)
    raiz: int = Field(default=0, ge=0, le=15)


class PedidoBusca(BaseModel):
    model_config = ConfigDict(extra="forbid")

    termo: str = Field(min_length=2, max_length=120)
    caminho: str = Field(default=".", max_length=1024)
    raiz: int = Field(default=0, ge=0, le=15)

    @field_validator("termo")
    @classmethod
    def _termo_seguro(cls, valor: str) -> str:
        return validar_texto(valor, maximo=120)

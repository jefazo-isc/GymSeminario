"""Ensamblador unificado de datos para la tesina completa espacioGYM (GROM 21)."""

from __future__ import annotations

from typing import Any

from tesina_parte1 import get_parte1
from tesina_parte2 import get_parte2


def get_tesina_data() -> dict[str, Any]:
    """Combina preliminares, cuerpo completo (I-VI), referencias APA 7 y anexos."""
    p1 = get_parte1()
    p2 = get_parte2()
    return {
        "meta": p1["meta"],
        "agradecimientos": p1["agradecimientos"],
        "dedicatorias": p1["dedicatorias"],
        "acronimos": p1["acronimos"],
        "resumen": p1["resumen"],
        "abstract": p1["abstract"],
        "cuerpo": p1["cuerpo_parte1"] + p2["cuerpo_parte2"],
        "referencias": p2["referencias"],
        "anexos": p2["anexos"],
    }

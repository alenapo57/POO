"""Utilidades de formato compartidas."""

from src.model.domain.tipos import Moneda


def formatear_monto(valor: float, moneda: Moneda) -> str:
    """Da formato "$2.000.000" (pesos) o "US$2.000.000" (dólares)."""
    simbolo = "US$" if moneda == Moneda.USD else "$"
    return f"{simbolo}{valor:,.0f}".replace(",", ".")

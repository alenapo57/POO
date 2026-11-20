"""Utilidades de formato compartidas entre las capas de services y view."""


def formatear_precio(valor: float) -> str:
    """Da formato "$100.000" a un monto en pesos."""
    return f"${valor:,.0f}".replace(",", ".")

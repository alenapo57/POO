"""
Capa Vista: única responsable de mostrarle algo al usuario. Ninguna otra
capa hace `print` -- si mañana esto pasa a ser una API o una interfaz
gráfica, alcanza con reemplazar esta clase.
"""

from __future__ import annotations

from src.model.domain.compra import Compra
from src.model.domain.pedido import Pedido
from src.model.utils import formatear_precio


class ConsolaView:
    def mostrar_titulo(self, titulo: str) -> None:
        print("\n" + "=" * 65)
        print(titulo)
        print("=" * 65)

    def mostrar_calculo_compra(self, compra: Compra) -> None:
        print(f"Precio inicial: {formatear_precio(compra.precio_inicial)}")
        for descripcion, precio in compra.historial:
            print(f"  -> {descripcion:40s} {formatear_precio(precio)}")
        print(f"Precio final: {formatear_precio(compra.precio_final)}")

    def mostrar_inicio_pedido(self, pedido: Pedido) -> None:
        print(f"\n--- Procesando {pedido.id_pedido} ---")

    def mostrar_resultado_pedido(self, pedido: Pedido) -> None:
        for nombre, ok, motivo in pedido.pasos:
            estado = "OK" if ok else f"ERROR - {motivo}"
            print(f"  {nombre}: {estado}")
        if pedido.aprobado:
            print(f"Resultado: APROBADO. Precio final: {formatear_precio(pedido.precio_final)}")
        else:
            print(f"Resultado: RECHAZADO en '{pedido.handler_rechazo}'. Motivo: {pedido.motivo_rechazo}")

    def mostrar_pedidos_persistidos(self, pedidos: list[Pedido]) -> None:
        print("\nPedidos guardados en el DAO:")
        for pedido in pedidos:
            estado = "APROBADO" if pedido.aprobado else "RECHAZADO"
            print(f"  {pedido.id_pedido}: {estado}")

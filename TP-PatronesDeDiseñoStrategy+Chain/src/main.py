"""
Script de demostración del TP de Patrones de Diseño (Strategy + Chain of
Responsibility), organizado siguiendo la arquitectura Model (domain +
services + dao) - Vista - Controlador.
"""

from src.controller.tienda_controller import TiendaController
from src.model.dao.pedido_dao import PedidoDAOMemoria
from src.model.domain.compra import Compra
from src.model.domain.pedido import Pedido
from src.model.services.estrategias_precio import (
    ClientePremium,
    ClienteVIP,
    DescuentoBlackFriday,
    DescuentoPorCantidad,
    EnvioExpress,
    EnvioNormal,
    PromocionPorcentual,
)
from src.model.services.validacion_pedido_service import ValidacionPedidoService
from src.view.consola_view import ConsolaView


def demo_calculo_precio(controller: TiendaController) -> float:
    controller.mostrar_titulo("PARTE 1 - STRATEGY: cálculo del precio final de una compra")

    # Compra de ejemplo del enunciado:
    # $100.000, cliente VIP, 12 productos, promo especial del 5% y envío Express
    compra = Compra(precio_inicial=100_000, cantidad_productos=12)
    compra.agregar_estrategia(ClienteVIP())
    compra.agregar_estrategia(DescuentoPorCantidad())
    compra.agregar_estrategia(PromocionPorcentual(5, "Promoción especial"))
    compra.agregar_estrategia(EnvioExpress())
    return controller.calcular_precio_compra(compra)


def demo_validacion_pedidos(controller: TiendaController, precio_calculado: float) -> None:
    controller.mostrar_titulo("PARTE 2 - CHAIN OF RESPONSIBILITY: validación de pedidos")

    pedido_aprobado = Pedido(
        "PED-001", cliente_habilitado=True, stock_disponible=True,
        pago_aprobado=True, precio_final=precio_calculado,
    )
    pedido_sin_stock = Pedido(
        "PED-002", cliente_habilitado=True, stock_disponible=False,
        pago_aprobado=True, precio_final=45_000,
    )
    pedido_pago_rechazado = Pedido(
        "PED-003", cliente_habilitado=True, stock_disponible=True,
        pago_aprobado=False, precio_final=60_000,
    )

    validacion_service = ValidacionPedidoService()
    for pedido in (pedido_aprobado, pedido_sin_stock, pedido_pago_rechazado):
        controller.procesar_pedido(pedido, validacion_service)


def demo_desafio(controller: TiendaController) -> None:
    controller.mostrar_titulo("DESAFÍO: nueva estrategia y nuevo validador, sin tocar los existentes")

    print("\n> Compra con DescuentoBlackFriday combinado con estrategias existentes:")
    compra = Compra(precio_inicial=100_000, cantidad_productos=3)
    compra.agregar_estrategia(ClientePremium())
    compra.agregar_estrategia(DescuentoBlackFriday())
    compra.agregar_estrategia(EnvioNormal())
    precio_final = controller.calcular_precio_compra(compra)

    validacion_con_limite = ValidacionPedidoService(incluir_limite_compra=True)

    pedido_ok = Pedido(
        "PED-004", cliente_habilitado=True, stock_disponible=True,
        pago_aprobado=True, precio_final=precio_final,
    )
    controller.procesar_pedido(pedido_ok, validacion_con_limite)

    print("\n> Pedido que supera el límite de compra (nuevo validador):")
    pedido_excede_limite = Pedido(
        "PED-005", cliente_habilitado=True, stock_disponible=True,
        pago_aprobado=True, precio_final=800_000,
    )
    controller.procesar_pedido(pedido_excede_limite, validacion_con_limite)


def main() -> None:
    controller = TiendaController(view=ConsolaView(), pedido_dao=PedidoDAOMemoria())

    precio = demo_calculo_precio(controller)
    demo_validacion_pedidos(controller, precio)
    demo_desafio(controller)

    controller.mostrar_titulo("PEDIDOS PERSISTIDOS (capa DAO)")
    controller.mostrar_pedidos_persistidos()


if __name__ == "__main__":
    main()

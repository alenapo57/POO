"""
Script de demostración del TP Patrón Builder, organizado siguiendo la
arquitectura Model (domain + services) - Vista - Controlador.

Se corre desde TP-PatronesDiseñoBuilder/ con:
    python -m src.main
"""

from src.controller.cuenta_controller import CuentaController
from src.model.domain.cuenta_bancaria_builder import CuentaBancariaBuilder
from src.model.services.cuenta_director import CuentaDirector
from src.view.consola_view import ConsolaView


def demo_ejemplos_consigna(controller: CuentaController) -> None:
    controller.mostrar_titulo("EJEMPLOS DE LA CONSIGNA (usando el Director)")
    director = CuentaDirector()

    controller.mostrar_subtitulo("Cliente básico:")
    builder_basico = director.construir_cliente_basico(CuentaBancariaBuilder("Federico Gómez", "35123456"))
    controller.crear_cuenta(builder_basico)

    controller.mostrar_subtitulo("Cliente premium:")
    builder_premium = director.construir_cliente_premium(CuentaBancariaBuilder("Laura Fernández", "28987654"))
    controller.crear_cuenta(builder_premium)


def demo_configuraciones_a_medida(controller: CuentaController) -> None:
    controller.mostrar_titulo("OTRAS CONFIGURACIONES (usando el Builder directamente)")

    controller.mostrar_subtitulo("Caja de ahorro en dólares, solo Home Banking y límite de US$1.000:")
    controller.crear_cuenta(
        CuentaBancariaBuilder("Martín Ruiz", "40111222")
        .en_dolares()
        .con_home_banking()
        .con_limite_extraccion(1_000)
    )

    controller.mostrar_subtitulo("Cuenta mínima (solo titular y DNI, el resto por defecto):")
    controller.crear_cuenta(CuentaBancariaBuilder("Sofía López", "42333444"))


def demo_validaciones(controller: CuentaController) -> None:
    controller.mostrar_titulo("VALIDACIONES DEL BUILDER (build() rechaza configuraciones inválidas)")

    controller.mostrar_subtitulo("Caja de ahorro con chequera:")
    controller.crear_cuenta(CuentaBancariaBuilder("Pedro Díaz", "33444555").caja_de_ahorro().con_chequera())

    controller.mostrar_subtitulo("DNI con letras:")
    controller.crear_cuenta(CuentaBancariaBuilder("Ana Torres", "12AB5678"))

    controller.mostrar_subtitulo("Límite de extracción negativo:")
    controller.crear_cuenta(CuentaBancariaBuilder("Lucas Sosa", "39555666").con_limite_extraccion(-500))


def main() -> None:
    controller = CuentaController(view=ConsolaView())

    demo_ejemplos_consigna(controller)
    demo_configuraciones_a_medida(controller)
    demo_validaciones(controller)


if __name__ == "__main__":
    main()

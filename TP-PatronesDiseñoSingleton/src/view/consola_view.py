"""
Capa Vista: única responsable de mostrarle algo al usuario. Ninguna otra
capa hace `print` -- el Logger guarda los eventos y es esta clase la que
los muestra en consola.
"""


class ConsolaView:
    def mostrar_titulo(self, titulo: str) -> None:
        print("\n" + "=" * 65)
        print(titulo)
        print("=" * 65)

    def mostrar_registros(self, registros: list[str]) -> None:
        for registro in registros:
            print(registro)

    def mostrar_instancias(self, instancias: list[tuple[str, int]]) -> None:
        for nombre, id_logger in instancias:
            print(f"  Logger usado por {nombre:16s} -> id {id_logger}")

    def mostrar_verificacion(self, misma_instancia: bool) -> None:
        if misma_instancia:
            print("Resultado: TODAS las clases usan la MISMA instancia de Logger.")
        else:
            print("Resultado: ERROR, hay más de una instancia de Logger.")

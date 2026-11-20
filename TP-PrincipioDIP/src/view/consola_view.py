"""
Capa Vista: única responsable de mostrarle algo al usuario. Ninguna otra
capa hace `print` -- los canales de mensajería devuelven el texto del envío
simulado y es esta clase la que lo muestra en consola.
"""


class ConsolaView:
    def mostrar_titulo(self, titulo: str) -> None:
        print("\n" + "=" * 65)
        print(titulo)
        print("=" * 65)

    def mostrar_subtitulo(self, texto: str) -> None:
        print(f"\n> {texto}")

    def mostrar_envio(self, resultado: str) -> None:
        # Si la notificación salió por varios canales, el resultado trae
        # una línea por canal.
        for linea in resultado.splitlines():
            print(f"  {linea}")

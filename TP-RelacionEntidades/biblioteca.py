"""
╔══════════════════════════════════════════════════════════════════╗
║         SISTEMA DE GESTIÓN DE BIBLIOTECA - POO en Python        ║
╠══════════════════════════════════════════════════════════════════╣
║  TEMA: Biblioteca de libros físicos                              ║
║                                                                  ║
║  CLASES Y RELACIONES:                                            ║
║  • Autor     → Representa a un escritor. Es COMPUESTO por Libro.║
║  • Libro     → Tiene un Autor (asociación). Pertenece a          ║
║                Biblioteca (agregación).                          ║
║  • Socio     → Miembro de la biblioteca. Realiza Préstamos.     ║
║  • Prestamo  → DEPENDE de Libro y Socio (asociación doble).     ║
║  • Biblioteca→ CONTIENE Libros, Socios y Préstamos (composición)║
╚══════════════════════════════════════════════════════════════════╝
"""

import json
import os
from datetime import datetime, timedelta


# ─────────────────────────────────────────────
#  CLASE 1: Autor
# ─────────────────────────────────────────────
class Autor:
    """Representa al autor de uno o más libros."""

    def __init__(self, nombre: str, nacionalidad: str, anio_nacimiento: int):
        self.__nombre = nombre
        self.__nacionalidad = nacionalidad
        self.__anio_nacimiento = self.__validar_anio(anio_nacimiento)

    # ── Validaciones ──
    def __validar_anio(self, anio: int) -> int:
        anio_actual = datetime.now().year
        if not (1000 <= anio <= anio_actual):
            raise ValueError(f"Año de nacimiento inválido: {anio}")
        return anio

    # ── Getters / Setters ──
    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def nacionalidad(self) -> str:
        return self.__nacionalidad

    @property
    def anio_nacimiento(self) -> int:
        return self.__anio_nacimiento

    @nombre.setter
    def nombre(self, valor: str):
        if not valor.strip():
            raise ValueError("El nombre del autor no puede estar vacío.")
        self.__nombre = valor.strip()

    # ── Métodos ──
    def edad(self) -> int:
        return datetime.now().year - self.__anio_nacimiento

    def to_dict(self) -> dict:
        return {
            "nombre": self.__nombre,
            "nacionalidad": self.__nacionalidad,
            "anio_nacimiento": self.__anio_nacimiento,
        }

    def __str__(self) -> str:
        return (f"Autor: {self.__nombre} | "
                f"Nac.: {self.__anio_nacimiento} | "
                f"Nacionalidad: {self.__nacionalidad}")

    def __repr__(self) -> str:
        return f"Autor('{self.__nombre}')"


# ─────────────────────────────────────────────
#  CLASE 2: Libro
#  Relación: ASOCIACIÓN con Autor (un Libro tiene un Autor)
# ─────────────────────────────────────────────
class Libro:
    """Representa un ejemplar físico de un libro en la biblioteca."""

    def __init__(self, isbn: str, titulo: str, autor: Autor,
                 genero: str, anio_publicacion: int, copias: int = 1):
        self.__isbn = self.__validar_isbn(isbn)
        self.__titulo = titulo
        self.__autor = autor          # ASOCIACIÓN con Autor
        self.__genero = genero
        self.__anio_publicacion = anio_publicacion
        self.__copias_totales = self.__validar_positivo(copias, "copias")
        self.__copias_disponibles = copias

    # ── Validaciones ──
    @staticmethod
    def __validar_isbn(isbn: str) -> str:
        isbn = isbn.replace("-", "").replace(" ", "")
        if not (len(isbn) in (10, 13) and isbn.isdigit()):
            raise ValueError(f"ISBN inválido: '{isbn}'. Debe tener 10 o 13 dígitos.")
        return isbn

    @staticmethod
    def __validar_positivo(valor: int, campo: str) -> int:
        if valor < 1:
            raise ValueError(f"El campo '{campo}' debe ser mayor a 0.")
        return valor

    # ── Getters / Setters ──
    @property
    def isbn(self) -> str:
        return self.__isbn

    @property
    def titulo(self) -> str:
        return self.__titulo

    @property
    def autor(self) -> Autor:
        return self.__autor

    @property
    def genero(self) -> str:
        return self.__genero

    @property
    def anio_publicacion(self) -> int:
        return self.__anio_publicacion

    @property
    def copias_totales(self) -> int:
        return self.__copias_totales

    @property
    def copias_disponibles(self) -> int:
        return self.__copias_disponibles

    @property
    def disponible(self) -> bool:
        return self.__copias_disponibles > 0

    # ── Métodos ──
    def prestar(self) -> bool:
        """Descuenta una copia disponible. Retorna True si fue exitoso."""
        if self.__copias_disponibles > 0:
            self.__copias_disponibles -= 1
            return True
        return False

    def devolver(self):
        """Incrementa las copias disponibles al devolver un ejemplar."""
        if self.__copias_disponibles < self.__copias_totales:
            self.__copias_disponibles += 1

    def to_dict(self) -> dict:
        return {
            "isbn": self.__isbn,
            "titulo": self.__titulo,
            "autor": self.__autor.to_dict(),
            "genero": self.__genero,
            "anio_publicacion": self.__anio_publicacion,
            "copias_totales": self.__copias_totales,
            "copias_disponibles": self.__copias_disponibles,
        }

    def __str__(self) -> str:
        estado = (f"Disponibles: {self.__copias_disponibles}/{self.__copias_totales}")
        return (f"[{self.__isbn}] '{self.__titulo}' — {self.__autor.nombre} "
                f"({self.__anio_publicacion}) | {self.__genero} | {estado}")

    def __repr__(self) -> str:
        return f"Libro(isbn='{self.__isbn}', titulo='{self.__titulo}')"


# ─────────────────────────────────────────────
#  CLASE 3: Socio
#  Relación: Un Socio REALIZA Préstamos (composición débil)
# ─────────────────────────────────────────────
class Socio:
    """Representa a un miembro registrado en la biblioteca."""

    _contador_id = 1  # Variable de clase para generar IDs únicos

    def __init__(self, nombre: str, email: str, telefono: str):
        self.__id = Socio._contador_id
        Socio._contador_id += 1
        self.__nombre = nombre
        self.__email = self.__validar_email(email)
        self.__telefono = telefono
        self.__fecha_registro = datetime.now().strftime("%d/%m/%Y")
        self.__prestamos_activos: list["Prestamo"] = []   # COMPOSICIÓN con Préstamos

    # ── Validaciones ──
    @staticmethod
    def __validar_email(email: str) -> str:
        if "@" not in email or "." not in email.split("@")[-1]:
            raise ValueError(f"Email inválido: '{email}'")
        return email.lower().strip()

    # ── Getters / Setters ──
    @property
    def id(self) -> int:
        return self.__id

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def email(self) -> str:
        return self.__email

    @property
    def telefono(self) -> str:
        return self.__telefono

    @property
    def fecha_registro(self) -> str:
        return self.__fecha_registro

    @property
    def prestamos_activos(self) -> list:
        return list(self.__prestamos_activos)   # copia defensiva

    # ── Métodos ──
    def agregar_prestamo(self, prestamo: "Prestamo"):
        self.__prestamos_activos.append(prestamo)

    def quitar_prestamo(self, prestamo: "Prestamo"):
        if prestamo in self.__prestamos_activos:
            self.__prestamos_activos.remove(prestamo)

    def cantidad_prestamos(self) -> int:
        return len(self.__prestamos_activos)

    def to_dict(self) -> dict:
        return {
            "id": self.__id,
            "nombre": self.__nombre,
            "email": self.__email,
            "telefono": self.__telefono,
            "fecha_registro": self.__fecha_registro,
        }

    def __str__(self) -> str:
        return (f"Socio #{self.__id} | {self.__nombre} | "
                f"{self.__email} | Tel: {self.__telefono} | "
                f"Préstamos activos: {len(self.__prestamos_activos)}")

    def __repr__(self) -> str:
        return f"Socio(id={self.__id}, nombre='{self.__nombre}')"


# ─────────────────────────────────────────────
#  CLASE 4: Prestamo
#  Relación: ASOCIACIÓN DOBLE (depende de Libro y Socio)
# ─────────────────────────────────────────────
class Prestamo:
    """
    Registra el préstamo de un Libro a un Socio.
    Depende de ambas clases para existir.
    """

    _contador_id = 1
    DIAS_PRESTAMO = 14  # Plazo estándar en días

    def __init__(self, libro: Libro, socio: Socio):
        if not libro.disponible:
            raise ValueError(f"El libro '{libro.titulo}' no tiene copias disponibles.")
        if socio.cantidad_prestamos() >= 3:
            raise ValueError(f"El socio '{socio.nombre}' ya tiene 3 préstamos activos (límite máximo).")

        self.__id = Prestamo._contador_id
        Prestamo._contador_id += 1
        self.__libro = libro                    # ASOCIACIÓN con Libro
        self.__socio = socio                    # ASOCIACIÓN con Socio
        self.__fecha_prestamo = datetime.now()
        self.__fecha_devolucion_esperada = (
            self.__fecha_prestamo + timedelta(days=self.DIAS_PRESTAMO)
        )
        self.__fecha_devolucion_real: datetime | None = None
        self.__activo = True

        # Notificar a las partes involucradas
        libro.prestar()
        socio.agregar_prestamo(self)

    # ── Getters ──
    @property
    def id(self) -> int:
        return self.__id

    @property
    def libro(self) -> Libro:
        return self.__libro

    @property
    def socio(self) -> Socio:
        return self.__socio

    @property
    def activo(self) -> bool:
        return self.__activo

    @property
    def fecha_prestamo(self) -> str:
        return self.__fecha_prestamo.strftime("%d/%m/%Y")

    @property
    def fecha_devolucion_esperada(self) -> str:
        return self.__fecha_devolucion_esperada.strftime("%d/%m/%Y")

    @property
    def fecha_devolucion_real(self) -> str | None:
        if self.__fecha_devolucion_real:
            return self.__fecha_devolucion_real.strftime("%d/%m/%Y")
        return None

    # ── Métodos ──
    def esta_vencido(self) -> bool:
        """Retorna True si el préstamo está activo y pasó la fecha límite."""
        return self.__activo and datetime.now() > self.__fecha_devolucion_esperada

    def devolver(self):
        """Registra la devolución del libro."""
        if not self.__activo:
            raise ValueError("Este préstamo ya fue finalizado.")
        self.__activo = False
        self.__fecha_devolucion_real = datetime.now()
        self.__libro.devolver()
        self.__socio.quitar_prestamo(self)

    def dias_restantes(self) -> int:
        """Días que quedan para la devolución (negativo si está vencido)."""
        delta = self.__fecha_devolucion_esperada - datetime.now()
        return delta.days

    def to_dict(self) -> dict:
        return {
            "id": self.__id,
            "isbn_libro": self.__libro.isbn,
            "titulo_libro": self.__libro.titulo,
            "id_socio": self.__socio.id,
            "nombre_socio": self.__socio.nombre,
            "fecha_prestamo": self.__fecha_prestamo.isoformat(),
            "fecha_devolucion_esperada": self.__fecha_devolucion_esperada.isoformat(),
            "fecha_devolucion_real": (
                self.__fecha_devolucion_real.isoformat()
                if self.__fecha_devolucion_real else None
            ),
            "activo": self.__activo,
        }

    def __str__(self) -> str:
        estado = "ACTIVO" if self.__activo else "DEVUELTO"
        vencido = " ⚠ VENCIDO" if self.esta_vencido() else ""
        return (f"Préstamo #{self.__id} [{estado}{vencido}] | "
                f"'{self.__libro.titulo}' → {self.__socio.nombre} | "
                f"Prestado: {self.fecha_prestamo} | "
                f"Vence: {self.fecha_devolucion_esperada}")

    def __repr__(self) -> str:
        return f"Prestamo(id={self.__id}, activo={self.__activo})"


# ─────────────────────────────────────────────
#  CLASE 5: Biblioteca
#  Relación: COMPOSICIÓN — contiene Libros, Socios y Préstamos
# ─────────────────────────────────────────────
class Biblioteca:
    """
    Gestiona todos los recursos de la biblioteca.
    Compone instancias de Libro, Socio y Prestamo.
    """

    ARCHIVO_DATOS = "biblioteca_datos.json"

    def __init__(self, nombre: str, ciudad: str):
        self.__nombre = nombre
        self.__ciudad = ciudad
        self.__libros: dict[str, Libro] = {}      # isbn → Libro
        self.__socios: dict[int, Socio] = {}       # id   → Socio
        self.__prestamos: list[Prestamo] = []

    # ── Propiedades ──
    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def ciudad(self) -> str:
        return self.__ciudad

    # ─── GESTIÓN DE LIBROS ───────────────────
    def agregar_libro(self, libro: Libro):
        if libro.isbn in self.__libros:
            raise ValueError(f"Ya existe un libro con ISBN {libro.isbn}.")
        self.__libros[libro.isbn] = libro
        print(f"  ✔ Libro agregado: '{libro.titulo}'")

    def buscar_libro_isbn(self, isbn: str) -> Libro | None:
        return self.__libros.get(isbn.replace("-", "").replace(" ", ""))

    def buscar_libros_titulo(self, texto: str) -> list[Libro]:
        texto = texto.lower()
        return [l for l in self.__libros.values() if texto in l.titulo.lower()]

    def buscar_libros_autor(self, texto: str) -> list[Libro]:
        texto = texto.lower()
        return [l for l in self.__libros.values() if texto in l.autor.nombre.lower()]

    def listar_libros(self, solo_disponibles: bool = False) -> list[Libro]:
        libros = list(self.__libros.values())
        if solo_disponibles:
            libros = [l for l in libros if l.disponible]
        return libros

    # ─── GESTIÓN DE SOCIOS ───────────────────
    def registrar_socio(self, socio: Socio):
        self.__socios[socio.id] = socio
        print(f"  ✔ Socio registrado: '{socio.nombre}' (ID #{socio.id})")

    def buscar_socio_id(self, id_socio: int) -> Socio | None:
        return self.__socios.get(id_socio)

    def buscar_socios_nombre(self, texto: str) -> list[Socio]:
        texto = texto.lower()
        return [s for s in self.__socios.values() if texto in s.nombre.lower()]

    def listar_socios(self) -> list[Socio]:
        return list(self.__socios.values())

    # ─── GESTIÓN DE PRÉSTAMOS ────────────────
    def realizar_prestamo(self, isbn: str, id_socio: int) -> Prestamo:
        libro = self.buscar_libro_isbn(isbn)
        if not libro:
            raise ValueError(f"No se encontró libro con ISBN '{isbn}'.")
        socio = self.buscar_socio_id(id_socio)
        if not socio:
            raise ValueError(f"No se encontró socio con ID {id_socio}.")
        prestamo = Prestamo(libro, socio)
        self.__prestamos.append(prestamo)
        print(f"  ✔ Préstamo #{prestamo.id} registrado exitosamente.")
        return prestamo

    def registrar_devolucion(self, id_prestamo: int) -> Prestamo:
        prestamo = self.__buscar_prestamo(id_prestamo)
        if not prestamo:
            raise ValueError(f"No existe el préstamo #{id_prestamo}.")
        prestamo.devolver()
        print(f"  ✔ Devolución del préstamo #{id_prestamo} registrada.")
        return prestamo

    def listar_prestamos(self, solo_activos: bool = False) -> list[Prestamo]:
        if solo_activos:
            return [p for p in self.__prestamos if p.activo]
        return list(self.__prestamos)

    def prestamos_vencidos(self) -> list[Prestamo]:
        return [p for p in self.__prestamos if p.esta_vencido()]

    def __buscar_prestamo(self, id_prestamo: int) -> Prestamo | None:
        for p in self.__prestamos:
            if p.id == id_prestamo:
                return p
        return None

    # ─── ESTADÍSTICAS ────────────────────────
    def estadisticas(self) -> dict:
        total_libros = len(self.__libros)
        total_socios = len(self.__socios)
        prestamos_activos = sum(1 for p in self.__prestamos if p.activo)
        prestamos_vencidos = len(self.prestamos_vencidos())
        return {
            "total_libros": total_libros,
            "total_socios": total_socios,
            "prestamos_activos": prestamos_activos,
            "prestamos_vencidos": prestamos_vencidos,
            "total_prestamos_historicos": len(self.__prestamos),
        }

    # ─── PERSISTENCIA ────────────────────────
    def guardar_datos(self):
        """Guarda socios y libros en un archivo JSON."""
        datos = {
            "biblioteca": {"nombre": self.__nombre, "ciudad": self.__ciudad},
            "libros": [l.to_dict() for l in self.__libros.values()],
            "socios": [s.to_dict() for s in self.__socios.values()],
            "prestamos": [p.to_dict() for p in self.__prestamos],
        }
        with open(self.ARCHIVO_DATOS, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
        print(f"\n  💾 Datos guardados en '{self.ARCHIVO_DATOS}'.")

    def resumen(self) -> str:
        stats = self.estadisticas()
        return (
            f"\n{'═'*50}\n"
            f"  {self.__nombre} — {self.__ciudad}\n"
            f"{'═'*50}\n"
            f"  Libros en catálogo : {stats['total_libros']}\n"
            f"  Socios registrados : {stats['total_socios']}\n"
            f"  Préstamos activos  : {stats['prestamos_activos']}\n"
            f"  Préstamos vencidos : {stats['prestamos_vencidos']}\n"
            f"  Total histórico    : {stats['total_prestamos_historicos']}\n"
            f"{'═'*50}"
        )


# ═══════════════════════════════════════════════════════════════════
#  INTERFAZ DE MENÚ
# ═══════════════════════════════════════════════════════════════════

def separador(titulo: str = ""):
    if titulo:
        print(f"\n{'─'*50}")
        print(f"  {titulo}")
        print(f"{'─'*50}")
    else:
        print(f"{'─'*50}")


def mostrar_menu_principal():
    print(f"\n{'═'*50}")
    print("       BIBLIOTECA CENTRAL — MENÚ PRINCIPAL")
    print(f"{'═'*50}")
    print("  1. Gestión de Libros")
    print("  2. Gestión de Socios")
    print("  3. Gestión de Préstamos")
    print("  4. Búsquedas")
    print("  5. Estadísticas y resumen")
    print("  6. Guardar datos")
    print("  0. Salir")
    print(f"{'═'*50}")


def menu_libros(bib: Biblioteca):
    print("\n  [LIBROS]")
    print("  1. Listar todos")
    print("  2. Listar disponibles")
    print("  0. Volver")
    op = input("  Opción: ").strip()
    if op == "1":
        libros = bib.listar_libros()
        separador("CATÁLOGO COMPLETO")
        if not libros:
            print("  (No hay libros registrados)")
        for l in libros:
            print(f"  {l}")
    elif op == "2":
        libros = bib.listar_libros(solo_disponibles=True)
        separador("LIBROS DISPONIBLES")
        if not libros:
            print("  (No hay libros disponibles)")
        for l in libros:
            print(f"  {l}")


def menu_socios(bib: Biblioteca):
    print("\n  [SOCIOS]")
    print("  1. Listar todos")
    print("  0. Volver")
    op = input("  Opción: ").strip()
    if op == "1":
        socios = bib.listar_socios()
        separador("SOCIOS REGISTRADOS")
        if not socios:
            print("  (No hay socios registrados)")
        for s in socios:
            print(f"  {s}")


def menu_prestamos(bib: Biblioteca):
    print("\n  [PRÉSTAMOS]")
    print("  1. Ver préstamos activos")
    print("  2. Ver préstamos vencidos")
    print("  3. Registrar devolución")
    print("  0. Volver")
    op = input("  Opción: ").strip()
    if op == "1":
        prestamos = bib.listar_prestamos(solo_activos=True)
        separador("PRÉSTAMOS ACTIVOS")
        if not prestamos:
            print("  (No hay préstamos activos)")
        for p in prestamos:
            print(f"  {p}")
    elif op == "2":
        vencidos = bib.prestamos_vencidos()
        separador("PRÉSTAMOS VENCIDOS")
        if not vencidos:
            print("  (No hay préstamos vencidos)")
        for p in vencidos:
            print(f"  {p}")
    elif op == "3":
        try:
            id_p = int(input("  ID del préstamo a devolver: "))
            bib.registrar_devolucion(id_p)
        except ValueError as e:
            print(f"  ✘ Error: {e}")


def menu_busquedas(bib: Biblioteca):
    print("\n  [BÚSQUEDAS]")
    print("  1. Libro por título")
    print("  2. Libro por autor")
    print("  3. Libro por ISBN")
    print("  4. Socio por nombre")
    print("  0. Volver")
    op = input("  Opción: ").strip()
    if op == "1":
        texto = input("  Texto a buscar en título: ")
        resultados = bib.buscar_libros_titulo(texto)
        separador(f"Resultados para '{texto}'")
        for l in resultados:
            print(f"  {l}")
        if not resultados:
            print("  (Sin resultados)")
    elif op == "2":
        texto = input("  Nombre del autor: ")
        resultados = bib.buscar_libros_autor(texto)
        separador(f"Libros de autor '{texto}'")
        for l in resultados:
            print(f"  {l}")
        if not resultados:
            print("  (Sin resultados)")
    elif op == "3":
        isbn = input("  ISBN: ")
        libro = bib.buscar_libro_isbn(isbn)
        separador("Resultado")
        print(f"  {libro}" if libro else "  (No encontrado)")
    elif op == "4":
        texto = input("  Nombre del socio: ")
        resultados = bib.buscar_socios_nombre(texto)
        separador(f"Socios con nombre '{texto}'")
        for s in resultados:
            print(f"  {s}")
        if not resultados:
            print("  (Sin resultados)")


# ═══════════════════════════════════════════════════════════════════
#  DATOS DE EJEMPLO Y DEMOSTRACIÓN AUTOMÁTICA
# ═══════════════════════════════════════════════════════════════════

def cargar_datos_ejemplo(bib: Biblioteca):
    """Carga datos de prueba en la biblioteca."""
    print("\n" + "═"*50)
    print("  Cargando datos de ejemplo...")
    print("═"*50)

    # ── Autores ──
    autores = [
        Autor("Gabriel García Márquez", "Colombiana", 1927),
        Autor("Jorge Luis Borges",       "Argentina",  1899),
        Autor("Isabel Allende",          "Chilena",    1942),
        Autor("Mario Vargas Llosa",      "Peruana",    1936),
        Autor("Julio Cortázar",          "Argentina",  1914),
    ]

    # ── Libros (asociados a autores) ──
    libros = [
        Libro("9780307474728", "Cien años de soledad",
              autores[0], "Realismo mágico", 1967, copias=3),
        Libro("9780307350473", "El amor en los tiempos del cólera",
              autores[0], "Novela romántica", 1985, copias=2),
        Libro("9780142437247", "Ficciones",
              autores[1], "Cuentos fantásticos", 1944, copias=2),
        Libro("9780143125983", "El Aleph",
              autores[1], "Cuentos fantásticos", 1949, copias=1),
        Libro("9780553383287", "La casa de los espíritus",
              autores[2], "Realismo mágico", 1982, copias=2),
        Libro("9780374529048", "La ciudad y los perros",
              autores[3], "Narrativa", 1963, copias=2),
        Libro("9780394720852", "Rayuela",
              autores[4], "Novela experimental", 1963, copias=1),
    ]

    # ── Socios ──
    socios = [
        Socio("Ana López",       "ana.lopez@mail.com",      "2291-001122"),
        Socio("Carlos Pereira",  "c.pereira@gmail.com",     "2291-334455"),
        Socio("Marta Sánchez",   "marta.s@hotmail.com",     "2291-667788"),
        Socio("Diego Fernández", "dfernandez@yahoo.com",    "2291-990011"),
    ]

    # ── Agregar todo a la biblioteca ──
    print("\n  [Libros]")
    for libro in libros:
        bib.agregar_libro(libro)

    print("\n  [Socios]")
    for socio in socios:
        bib.registrar_socio(socio)

    return libros, socios


def demo_prestamos(bib: Biblioteca, libros: list, socios: list):
    """Simula una serie de préstamos y una devolución."""
    print("\n" + "═"*50)
    print("  Demo de Préstamos")
    print("═"*50)

    try:
        # Préstamo 1: Ana toma "Cien años de soledad"
        p1 = bib.realizar_prestamo(libros[0].isbn, socios[0].id)
        print(f"  → {p1}")

        # Préstamo 2: Carlos toma "Ficciones"
        p2 = bib.realizar_prestamo(libros[2].isbn, socios[1].id)
        print(f"  → {p2}")

        # Préstamo 3: Marta toma "Rayuela"
        p3 = bib.realizar_prestamo(libros[6].isbn, socios[2].id)
        print(f"  → {p3}")

        # Préstamo 4: Diego toma "La casa de los espíritus"
        p4 = bib.realizar_prestamo(libros[4].isbn, socios[3].id)
        print(f"  → {p4}")

        # Ana devuelve "Cien años de soledad"
        print("\n  [Devolución]")
        bib.registrar_devolucion(p1.id)
        print(f"  Estado libro tras devolución: {libros[0]}")

        # Intentar préstamo de libro agotado
        print("\n  [Intento de préstamo de libro único sin copias]")
        try:
            bib.realizar_prestamo(libros[6].isbn, socios[0].id)   # Rayuela ya prestado (1 copia)
        except ValueError as e:
            print(f"  ✘ Validación correcta: {e}")

    except ValueError as e:
        print(f"  ✘ Error inesperado: {e}")


def ejecutar_demo_automatica(bib: Biblioteca):
    """Ejecuta una demostración automática sin necesidad del menú."""
    libros, socios = cargar_datos_ejemplo(bib)
    demo_prestamos(bib, libros, socios)

    print(bib.resumen())

    print("\n  [Búsquedas de ejemplo]")
    separador("Libros de Borges")
    for l in bib.buscar_libros_autor("borges"):
        print(f"  {l}")

    separador("Búsqueda por título 'casa'")
    for l in bib.buscar_libros_titulo("casa"):
        print(f"  {l}")

    separador("Préstamos activos")
    for p in bib.listar_prestamos(solo_activos=True):
        print(f"  {p}")

    bib.guardar_datos()

    print("\n  Datos de ejemplo cargados correctamente.")
    print("  Puede continuar usando el menú interactivo.\n")
    return libros, socios


# ═══════════════════════════════════════════════════════════════════
#  PUNTO DE ENTRADA
# ═══════════════════════════════════════════════════════════════════

def main():
    bib = Biblioteca("Biblioteca Central", "Buenos Aires")

    print("╔══════════════════════════════════════════════════╗")
    print("║    SISTEMA DE GESTIÓN DE BIBLIOTECA — POO        ║")
    print("╠══════════════════════════════════════════════════╣")
    print("║  1. Ejecutar demostración automática             ║")
    print("║  2. Iniciar con menú interactivo (vacío)         ║")
    print("╚══════════════════════════════════════════════════╝")
    inicio = input("  Seleccioná una opción: ").strip()

    if inicio == "1":
        ejecutar_demo_automatica(bib)

    while True:
        mostrar_menu_principal()
        op = input("  Seleccioná una opción: ").strip()

        if op == "0":
            print("\n  Hasta luego.\n")
            break
        elif op == "1":
            menu_libros(bib)
        elif op == "2":
            menu_socios(bib)
        elif op == "3":
            menu_prestamos(bib)
        elif op == "4":
            menu_busquedas(bib)
        elif op == "5":
            print(bib.resumen())
        elif op == "6":
            bib.guardar_datos()
        else:
            print("  Opción inválida.")


if __name__ == "__main__":
    main()

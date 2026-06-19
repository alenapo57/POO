"""
SISTEMA DE TIENDA — Programación Orientada a Objetos
=====================================================
Clases:
  - Producto  : representa un artículo en venta
  - Cliente   : persona que compra
  - Carrito   : lista de productos de un cliente
  - Tienda    : gestiona productos y clientes
"""


# ──────────────────────────────────────────
#  CLASE 1: Producto
# ──────────────────────────────────────────
class Producto:
    def __init__(self, nombre, precio, stock):
        self.__nombre = nombre
        self.__precio = float(precio)
        self.__stock  = int(stock)

    @property
    def nombre(self):
        return self.__nombre

    @property
    def precio(self):
        return self.__precio

    @property
    def stock(self):
        return self.__stock

    def hay_stock(self):
        return self.__stock > 0

    def descontar_stock(self):
        if self.hay_stock():
            self.__stock -= 1
            return True
        return False

    def __str__(self):
        return f"{self.__nombre:<20} ${self.__precio:>7.2f}  (stock: {self.__stock})"


# ──────────────────────────────────────────
#  CLASE 2: Cliente
# ──────────────────────────────────────────
class Cliente:
    _siguiente_id = 1

    def __init__(self, nombre):
        self.__id     = Cliente._siguiente_id
        Cliente._siguiente_id += 1
        self.__nombre = nombre

    @property
    def id(self):
        return self.__id

    @property
    def nombre(self):
        return self.__nombre

    def __str__(self):
        return f"Cliente #{self.__id} — {self.__nombre}"


# ──────────────────────────────────────────
#  CLASE 3: Carrito
#  Asocia un Cliente con sus Productos
# ──────────────────────────────────────────
class Carrito:
    def __init__(self, cliente):
        self.__cliente  = cliente       # asociación con Cliente
        self.__items    = []            # lista de Productos

    @property
    def cliente(self):
        return self.__cliente

    def agregar(self, producto):
        if producto.descontar_stock():
            self.__items.append(producto)
            print(f"  ✔ '{producto.nombre}' agregado al carrito.")
        else:
            print(f"  ✘ Sin stock de '{producto.nombre}'.")

    def total(self):
        return sum(p.precio for p in self.__items)

    def mostrar(self):
        if not self.__items:
            print("  El carrito está vacío.")
            return
        print(f"\n  Carrito de {self.__cliente.nombre}:")
        print("  " + "-"*38)
        for p in self.__items:
            print(f"    {p.nombre:<20} ${p.precio:.2f}")
        print("  " + "-"*38)
        print(f"  Total: ${self.total():.2f}")

    def vaciar(self):
        self.__items.clear()
        print("  Carrito vaciado.")


# ──────────────────────────────────────────
#  CLASE 4: Tienda
#  Contiene los Productos y los Clientes
# ──────────────────────────────────────────
class Tienda:
    def __init__(self, nombre):
        self.__nombre    = nombre
        self.__productos = []           # composición con Producto
        self.__clientes  = []           # composición con Cliente

    def agregar_producto(self, producto):
        self.__productos.append(producto)

    def registrar_cliente(self, cliente):
        self.__clientes.append(cliente)

    def buscar_producto(self, nombre):
        nombre = nombre.lower()
        for p in self.__productos:
            if p.nombre.lower() == nombre:
                return p
        return None

    def buscar_cliente(self, id_cliente):
        for c in self.__clientes:
            if c.id == id_cliente:
                return c
        return None

    def mostrar_productos(self):
        print(f"\n  {'─'*38}")
        print(f"  Catálogo de {self.__nombre}")
        print(f"  {'─'*38}")
        if not self.__productos:
            print("  (Sin productos cargados)")
        for p in self.__productos:
            print(f"  {p}")
        print(f"  {'─'*38}")

    def mostrar_clientes(self):
        print(f"\n  Clientes registrados:")
        if not self.__clientes:
            print("  (Sin clientes)")
        for c in self.__clientes:
            print(f"  {c}")


# ──────────────────────────────────────────
#  MENÚ
# ──────────────────────────────────────────
def menu():
    # Datos de ejemplo
    tienda = Tienda("Mi Tienda")

    tienda.agregar_producto(Producto("Mochila",         2500,  5))
    tienda.agregar_producto(Producto("Auriculares",     4800,  3))
    tienda.agregar_producto(Producto("Teclado",         7200,  2))
    tienda.agregar_producto(Producto("Mouse",           3100,  4))
    tienda.agregar_producto(Producto("Lámpara LED",     1800,  6))

    tienda.registrar_cliente(Cliente("María González"))
    tienda.registrar_cliente(Cliente("Lucas Ramírez"))

    carrito_activo = None   # Carrito en uso

    while True:
        print("\n" + "="*42)
        print("        MI TIENDA — Menú Principal")
        print("="*42)
        print("  1. Ver productos")
        print("  2. Ver clientes")
        print("  3. Seleccionar cliente y abrir carrito")
        print("  4. Agregar producto al carrito")
        print("  5. Ver carrito y total")
        print("  6. Vaciar carrito")
        print("  0. Salir")
        print("="*42)

        opcion = input("  Opción: ").strip()

        if opcion == "0":
            print("\n  ¡Hasta luego!\n")
            break

        elif opcion == "1":
            tienda.mostrar_productos()

        elif opcion == "2":
            tienda.mostrar_clientes()

        elif opcion == "3":
            tienda.mostrar_clientes()
            try:
                id_c = int(input("  Ingresá el número de cliente: "))
                cliente = tienda.buscar_cliente(id_c)
                if cliente:
                    carrito_activo = Carrito(cliente)
                    print(f"  ✔ Carrito abierto para {cliente.nombre}.")
                else:
                    print("  ✘ Cliente no encontrado.")
            except ValueError:
                print("  ✘ Ingresá un número válido.")

        elif opcion == "4":
            if not carrito_activo:
                print("  ✘ Primero seleccioná un cliente (opción 3).")
            else:
                tienda.mostrar_productos()
                nombre = input("  Nombre del producto a agregar: ").strip()
                producto = tienda.buscar_producto(nombre)
                if producto:
                    carrito_activo.agregar(producto)
                else:
                    print("  ✘ Producto no encontrado.")

        elif opcion == "5":
            if not carrito_activo:
                print("  ✘ Primero seleccioná un cliente (opción 3).")
            else:
                carrito_activo.mostrar()

        elif opcion == "6":
            if not carrito_activo:
                print("  ✘ No hay carrito activo.")
            else:
                carrito_activo.vaciar()

        else:
            print("  Opción inválida.")


# ──────────────────────────────────────────
#  INICIO
# ──────────────────────────────────────────
if __name__ == "__main__":
    menu()

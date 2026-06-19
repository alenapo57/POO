from abc import ABC, abstractmethod

# Clase abstracta
class Empleado(ABC):
    def __init__(self, nombre, salario_base):
        self.nombre = nombre
        self.salario_base = salario_base

    def mostrar_info(self):
        print("Nombre:", self.nombre)

    @abstractmethod
    def calcular_salario(self):
        pass


# Tiempo completo (salario fijo)
class EmpleadoTiempoCompleto(Empleado):
    def calcular_salario(self):
        return self.salario_base


# Por hora
class EmpleadoPorHora(Empleado):
    def __init__(self, nombre, salario_base, horas):
        super().__init__(nombre, salario_base)
        self.horas = horas

    def calcular_salario(self):
        return self.salario_base * self.horas


# Con comisión
class EmpleadoComision(Empleado):
    def __init__(self, nombre, salario_base, ventas):
        super().__init__(nombre, salario_base)
        self.ventas = ventas

    def calcular_salario(self):
        return self.salario_base + (self.ventas * 0.1)


# EXTRA: empleado con bono
class EmpleadoBono(Empleado):
    def __init__(self, nombre, salario_base, bono):
        super().__init__(nombre, salario_base)
        self.bono = bono

    def calcular_salario(self):
        return self.salario_base + self.bono


# Crear objetos
e1 = EmpleadoTiempoCompleto("Juan", 1000)
e2 = EmpleadoPorHora("Ana", 10, 80)
e3 = EmpleadoComision("Luis", 500, 2000)
e4 = EmpleadoBono("Sofia", 900, 200)  # extra

# Lista
empleados = [e1, e2, e3, e4]

# Recorrer
for e in empleados:
    e.mostrar_info()
    print("Salario:", e.calcular_salario())
    print("-----")
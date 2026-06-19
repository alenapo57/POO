abstract class Empleado {
    protected String nombre;
    protected double salarioBase;

    public Empleado(String nombre, double salarioBase) {
        this.nombre = nombre;
        this.salarioBase = salarioBase;
    }

    public void mostrarInfo() {
        System.out.println("Nombre: " + nombre);
    }

    public abstract double calcularSalario();
}


// Tiempo completo
class EmpleadoTiempoCompleto extends Empleado {

    public EmpleadoTiempoCompleto(String nombre, double salarioBase) {
        super(nombre, salarioBase);
    }

    @Override
    public double calcularSalario() {
        return salarioBase;
    }
}


// Por hora
class EmpleadoPorHora extends Empleado {
    private int horas;

    public EmpleadoPorHora(String nombre, double salarioBase, int horas) {
        super(nombre, salarioBase);
        this.horas = horas;
    }

    @Override
    public double calcularSalario() {
        return salarioBase * horas;
    }
}


// Comisión
class EmpleadoComision extends Empleado {
    private double ventas;

    public EmpleadoComision(String nombre, double salarioBase, double ventas) {
        super(nombre, salarioBase);
        this.ventas = ventas;
    }

    @Override
    public double calcularSalario() {
        return salarioBase + (ventas * 0.1);
    }
}


// EXTRA
class EmpleadoBono extends Empleado {
    private double bono;

    public EmpleadoBono(String nombre, double salarioBase, double bono) {
        super(nombre, salarioBase);
        this.bono = bono;
    }

    @Override
    public double calcularSalario() {
        return salarioBase + bono;
    }
}


public class Main {
    public static void main(String[] args) {

        Empleado e1 = new EmpleadoTiempoCompleto("Juan", 1000);
        Empleado e2 = new EmpleadoPorHora("Ana", 10, 80);
        Empleado e3 = new EmpleadoComision("Luis", 500, 2000);
        Empleado e4 = new EmpleadoBono("Sofia", 900, 200); // extra

        Empleado[] empleados = {e1, e2, e3, e4};

        for (Empleado e : empleados) {
            e.mostrarInfo();
            System.out.println("Salario: " + e.calcularSalario());
            System.out.println("-----");
        }
    }
}
class Empleado:
    def __init__(self, nombre, puesto, salario):
        self.nombre = nombre
        self.puesto = puesto
        self.salario = salario

    def mostrar_info(self):
        print(f"Empleado: {self.nombre}, Puesto: {self.puesto}, Salario: ${self.salario}")


class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def mostrar_info(self):
        print(f"Producto: {self.nombre}, Precio: ${self.precio}, Stock: {self.stock}")


class Ferreteria:
    def __init__(self, nombre, direccion):
        self.nombre = nombre
        self.direccion = direccion
        self.empleados = []
        self.productos = []

    def agregar_empleado(self, empleado):
        self.empleados.append(empleado)
        print(f"Empleado {empleado.nombre} agregado a la ferretería {self.nombre}")

    def mostrar_empleados(self):
        print(f"\nEmpleados en la ferretería {self.nombre}:")
        if not self.empleados:
            print("No hay empleados registrados.")
        else:
            for emp in self.empleados:
                emp.mostrar_info()

    def consultar_empleado(self, nombre):
        print(f"\nBuscando empleado: {nombre}...")
        for emp in self.empleados:
            if emp.nombre.lower() == nombre.lower():
                print("Empleado encontrado:")
                emp.mostrar_info()
                return
        print("Empleado no encontrado.")

    def agregar_producto(self, producto):
        self.productos.append(producto)
        print(f"Producto {producto.nombre} agregado a la ferretería {self.nombre}")

    def mostrar_productos(self):
        print(f"\nProductos en la ferretería {self.nombre}:")
        if not self.productos:
            print("No hay productos registrados.")
        else:
            for prod in self.productos:
                prod.mostrar_info()

    def consultar_producto(self, nombre):
        print(f"\nBuscando producto: {nombre}...")
        for prod in self.productos:
            if prod.nombre.lower() == nombre.lower():
                print("Producto encontrado:")
                prod.mostrar_info()
                return
        print("Producto no encontrado.")


ferreteria1 = Ferreteria("Ferretería El Tornillo", "Río Cutzamala #5")

while True:
    print("\n--- MENÚ FERRETERÍA ---")
    print("1. Agregar empleado")
    print("2. Consultar empleado")
    print("3. Mostrar todos los empleados")
    print("4. Salir")
    print("5. Agregar producto")
    print("6. Buscar producto")
    print("7. Mostrar todos los productos")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre = input("Ingrese el nombre del empleado: ")
        puesto = input("Ingrese el puesto del empleado: ")
        salario = float(input("Ingrese el salario del empleado: "))

        nuevo_empleado = Empleado(nombre, puesto, salario)
        ferreteria1.agregar_empleado(nuevo_empleado)

    elif opcion == "2":
        nombre = input("Ingrese el nombre del empleado a consultar: ")
        ferreteria1.consultar_empleado(nombre)

    elif opcion == "3":
        ferreteria1.mostrar_empleados()

    elif opcion == "4":
        print("Saliendo del sistema...")
        break

    elif opcion == "5":
        nombre = input("Ingrese el nombre del producto: ")
        precio = float(input("Ingrese el precio del producto: "))
        stock = int(input("Ingrese el stock del producto: "))

        nuevo_producto = Producto(nombre, precio, stock)
        ferreteria1.agregar_producto(nuevo_producto)

    elif opcion == "6":
        nombre = input("Ingrese el nombre del producto a consultar: ")
        ferreteria1.consultar_producto(nombre)

    elif opcion == "7":
        ferreteria1.mostrar_productos()

    else:
        print("Opción no válida. Intente de nuevo.")
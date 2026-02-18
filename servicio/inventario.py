import os
from modelos.producto import Producto


class Inventario:
    #clase que gestiona el inventario con persistencia en archivo

    def __init__(self, archivo="inventario.txt"):
        self.productos = []
        self.archivo = archivo
        self.cargar_desde_archivo()

    #cargar productos desde el archivo al iniciar el programa
    def cargar_desde_archivo(self):
        try:
            # evitar duplicados si se vuelve a cargar
            self.productos.clear()

            #si el archivo no existe, se crea
            if not os.path.exists(self.archivo):
                open(self.archivo, "w").close()
                print("Archivo de inventario creado.")
                return

            with open(self.archivo, "r", encoding="utf-8") as f:
                for linea in f:
                    try:
                        id_p, nombre, cantidad, precio = linea.strip().split(",")

                        producto = Producto(
                            int(id_p),
                            nombre,
                            int(cantidad),
                            float(precio)
                        )

                        self.productos.append(producto)

                    except ValueError:
                        #si la linea está dañada se ignora
                        print("Advertencia: linea corrupta ignorada.")

            print("Inventario cargado correctamente.")

        except FileNotFoundError:
            # por seguridad adicional
            open(self.archivo, "w").close()
            print("Archivo no encontrado, se creó uno nuevo.")

        except PermissionError:
            print("Error: no hay permisos para leer el archivo.")

    #guarda todo el inventario en el archivo
    def guardar_en_archivo(self):
        try:
            with open(self.archivo, "w", encoding="utf-8") as f:
                for p in self.productos:
                    linea = f"{p.get_id()},{p.get_nombre()},{p.get_cantidad()},{p.get_precio()}\n"
                    f.write(linea)

            print("Inventario guardado en archivo.")

        except PermissionError:
            print("Error: no hay permisos para escribir en el archivo.")

    #añadir producto
    def añadir_producto(self, producto):
        #validar id duplicado
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print("Error: ya existe un producto con ese id.")
                return

        self.productos.append(producto)
        self.guardar_en_archivo()
        print("Producto añadido correctamente.")

    #eliminar producto por id
    def eliminar_producto(self, id_producto):
        for p in self.productos:
            if p.get_id() == id_producto:
                self.productos.remove(p)
                self.guardar_en_archivo()
                print("Producto eliminado correctamente.")
                return

        print("Producto no encontrado.")

    #actualizar producto
    def actualizar_producto(self, id_producto, cantidad=None, precio=None):
        for p in self.productos:
            if p.get_id() == id_producto:

                if cantidad is not None:
                    p.set_cantidad(cantidad)

                if precio is not None:
                    p.set_precio(precio)

                self.guardar_en_archivo()
                print("Producto actualizado correctamente.")
                return

        print("Producto no encontrado.")

    #buscar producto por nombre
    def buscar_producto(self, nombre):
        encontrados = [
            p for p in self.productos
            if nombre.lower() in p.get_nombre().lower()
        ]

        if encontrados:
            for p in encontrados:
                print(p)
        else:
            print("No se encontraron productos.")

    #mostrar todo el inventario
    def mostrar_productos(self):
        if not self.productos:
            print("Inventario vacío.")
            return

        for p in self.productos:
            print(p)
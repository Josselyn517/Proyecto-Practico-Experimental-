class Restaurante:
    def __init__(self):
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print("\nLISTA DE PRODUCTOS")
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        print("\nLISTA DE CLIENTES")
        for cliente in self.clientes:
            print(cliente)
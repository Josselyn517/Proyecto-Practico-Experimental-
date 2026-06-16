
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

restaurante = Restaurante()

producto1 = Producto("Hamburguesa", 5.50)
producto2 = Producto("Pizza", 8.00)
producto3 = Producto("Gaseosa", 1.50)

cliente1 = Cliente("Juan Perez", "0991111111")
cliente2 = Cliente("Maria Lopez", "0982222222")

restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)

restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

print("SISTEMA DE GESTIÓN DE RESTAURANTE")

restaurante.mostrar_productos()
restaurante.mostrar_clientes()
print()
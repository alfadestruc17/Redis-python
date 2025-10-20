import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.producto import Producto, ProductoModel

def test_crud():
    model = ProductoModel()

    # Limpiar datos previos
    keys = model.redis.keys("producto:*")
    for key in keys:
        model.redis.delete(key)

    print("=== Pruebas CRUD de Productos ===")

    # Crear productos
    p1 = Producto(id="1", nombre="Laptop", precio=1500.0, descripcion="Laptop gaming")
    p2 = Producto(id="2", nombre="Mouse", precio=25.0, descripcion="Mouse inalámbrico")

    print("Creando productos...")
    model.crear(p1)
    model.crear(p2)
    print("Productos creados.")

    # Leer producto
    print("\nLeyendo producto con ID '1'...")
    producto = model.leer("1")
    if producto:
        print(f"Producto encontrado: {producto.nombre} - ${producto.precio}")
    else:
        print("Producto no encontrado.")

    # Actualizar producto
    print("\nActualizando producto con ID '1'...")
    p1_actualizado = Producto(id="1", nombre="Laptop Pro", precio=1800.0, descripcion="Laptop gaming profesional")
    model.actualizar(p1_actualizado)
    producto_actualizado = model.leer("1")
    if producto_actualizado:
        print(f"Producto actualizado: {producto_actualizado.nombre} - ${producto_actualizado.precio}")

    # Listar todos
    print("\nListando todos los productos...")
    productos = model.listar_todos()
    for p in productos:
        print(f"- {p.id}: {p.nombre} - ${p.precio}")

    # Borrar producto
    print("\nBorrando producto con ID '2'...")
    if model.borrar("2"):
        print("Producto borrado exitosamente.")
    else:
        print("Producto no encontrado.")

    # Listar después de borrar
    print("\nListando productos después de borrar...")
    productos = model.listar_todos()
    for p in productos:
        print(f"- {p.id}: {p.nombre} - ${p.precio}")

    print("\n=== Pruebas completadas ===")

if __name__ == "__main__":
    test_crud()
from flask import Blueprint, request, redirect, url_for, flash
from models.producto import Producto, ProductoModel
from views.producto_view import ProductoView

producto_bp = Blueprint('producto', __name__)
model = ProductoModel()

@producto_bp.route('/')
def index():
    productos = model.listar_todos()
    return ProductoView.render_lista(productos)

@producto_bp.route('/crear', methods=['GET', 'POST'])
def crear():
    if request.method == 'POST':
        try:
            id = request.form['id']
            nombre = request.form['nombre']
            precio = float(request.form['precio'])
            descripcion = request.form['descripcion']

            producto = Producto(id=id, nombre=nombre, precio=precio, descripcion=descripcion)
            model.crear(producto)
            flash('Producto creado exitosamente.')
            return redirect(url_for('producto.index'))
        except ValueError:
            flash('Error: Precio debe ser un número válido.')

    return ProductoView.render_formulario()

@producto_bp.route('/detalle/<id>')
def detalle(id):
    producto = model.leer(id)
    return ProductoView.render_detalle(producto)

@producto_bp.route('/editar/<id>', methods=['GET', 'POST'])
def editar(id):
    producto = model.leer(id)
    if not producto:
        flash('Producto no encontrado.')
        return redirect(url_for('producto.index'))

    if request.method == 'POST':
        try:
            nombre = request.form['nombre']
            precio = float(request.form['precio'])
            descripcion = request.form['descripcion']

            producto_actualizado = Producto(id=id, nombre=nombre, precio=precio, descripcion=descripcion)
            model.actualizar(producto_actualizado)
            flash('Producto actualizado exitosamente.')
            return redirect(url_for('producto.index'))
        except ValueError:
            flash('Error: Precio debe ser un número válido.')

    return ProductoView.render_formulario(producto)

@producto_bp.route('/borrar/<id>', methods=['POST'])
def borrar(id):
    if model.borrar(id):
        flash('Producto borrado exitosamente.')
    else:
        flash('Producto no encontrado.')
    return redirect(url_for('producto.index'))
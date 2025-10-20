from flask import render_template, request, redirect, url_for, flash

class ProductoView:
    @staticmethod
    def render_lista(productos):
        return render_template('lista.html', productos=productos)

    @staticmethod
    def render_formulario(producto=None):
        return render_template('formulario.html', producto=producto)

    @staticmethod
    def render_detalle(producto):
        return render_template('detalle.html', producto=producto)
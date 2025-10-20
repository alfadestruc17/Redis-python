from flask import Flask
from controllers.producto_controller import producto_bp

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta_aqui'  # Cambia esto por una clave segura

app.register_blueprint(producto_bp)

if __name__ == "__main__":
    app.run(debug=True)
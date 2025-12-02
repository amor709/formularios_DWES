from flask import Flask, render_template
from config import Config


from login.rutas import login_bp
from buscar.rutas import buscar_bp
from inspector.rutas import inspector_bp
from preferencias.rutas import preferencias_bp

app = Flask(__name__)
app.register_blueprint(login_bp)
app.register_blueprint(buscar_bp)
app.register_blueprint(inspector_bp)
app.register_blueprint(preferencias_bp)
app.config.from_object(Config)


if __name__ == '__main__':
    app.run()


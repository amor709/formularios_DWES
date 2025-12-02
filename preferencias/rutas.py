from flask import Blueprint, request, render_template

preferencias_bp = Blueprint('preferencias', __name__)

@preferencias_bp.route('/preferencias')
def preferencias():
    return render_template('preferencias.html')

@preferencias_bp.route('/guardar-preferencias',  methods = ["POST"])
def guardar_preferencias():
    tema = request.form.get("tema")
    fuente = request.form.get("fuente")
    idioma = request.form.get("idioma")
    return 

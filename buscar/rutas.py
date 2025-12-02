from flask import Blueprint, request, render_template

buscar_bp = Blueprint('buscar', __name__)

@buscar_bp.route('/buscar')
def buscar():
    error = None
    
    termino = request.args.get('q', '')
    if not termino:
        error = "Indica un término de búsqueda con ?q=algo"
        return error
    mensaje = f"Resultados de búsqueda para: {termino}"
    return render_template('confirmation.html',
                           mensaje=mensaje)

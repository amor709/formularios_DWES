from flask import Blueprint, request, render_template

inspector_bp = Blueprint('inspector', __name__)

@inspector_bp.route('/inspector', methods = ['GET', 'POST'])
def inspector():
    if request.method == "POST":
        info = {
            "metodo": request.method,
            "q": request.form.get('q'),
            "debug": request.form.get("debug"),
            "categoria": request.form.get("categoria"),
            "archivo": request.files.get("file"),
            "header": request.headers,
            "ip": request.remote_addr,
            "url": request.url
        }
        return render_template ('inspector_resultado.html', info = info)
    return render_template('formulario.html' 
                            )

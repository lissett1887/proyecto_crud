
from base.models.cita_model import Cita
from base.models.usuario_models import Usuario
from base.models.favorito_model import Favorito
from flask import render_template, request, redirect, session, Blueprint, flash, jsonify



bp = Blueprint('citas', __name__, url_prefix='/citas')
#cotrolador de citas
#todas las rutas relacionadas con la gestion de citas y favoritos.
bp = Blueprint('citas', __name__, url_prefix='/citas')
# Ruta para remover una cita de favoritos (AJAX)
@bp.route('/remover_favorito/<int:cita_id>', methods=['POST'])
def remover_favorito(cita_id):
    if 'usuario_id' not in session:
        return jsonify({'success': False, 'error': 'No autenticado'}), 401
    Favorito.remover_favorito(session.get('usuario_id'), cita_id)
    return jsonify({'success': True})


@bp.route('/agregar', methods=['POST'])
#ruta para agregar una nueva cita. Solo usuarios autentificados pueden agregar.
#Valida la cita y muestra si es necesario.
def agregar_cita():
    if 'usuario_id' not in session:
        return redirect('/')
    if not Cita.validar_cita(request.form):
        return redirect('/')
    data = {
         'cita': request.form['cita'],
        'autor_id': session.get('usuario_id')
    }
    Cita.guardar_cita(data)
    return redirect('/citas')

@bp.route('/editar/<int:cita_id>')
def pagina_editor(cita_id):
    #ruta para mostrar el formulario de edicion de una cita
    #solo el autor de la cita puede editar
    if 'usuario_id' not in session:
        return redirect('/')
    cita = Cita.obtener_por_id(cita_id)
    if not cita or cita.autor_id != session.get('usuario_id'):
        flash("No tienes permiso para editar esta cita.", 'error')
        return redirect('/citas')
    return render_template('editar_cita.html', cita=cita)


@bp.route('/procesar_editar', methods=['POST'])
def procesar_editar():
    #procesa la edicion de una cita
    #solo el autor puede editar
    if 'usuario_id' not in session:
        return redirect('/')
    cita_a_editar = Cita.obtener_por_id(request.form['cita_id'])
    if not cita_a_editar or cita_a_editar.autor_id != session.get('usuario_id'):
        flash("No tienes permiso para editar esta cita.", 'error')
        return redirect('/citas')
    if not Cita.validar_cita(request.form):
        return redirect(f"/citas/editar/{request.form['id']}")
    Cita.actualizar_cita(request.form)
    return redirect('/citas')

@bp.route('/borrar/<int:cita_id>')
def borrar_cita(cita_id):
    #ruta para borrar una cita
    #solo el autor puede borrar su cita
    if 'usuario_id' not in session:
        return redirect('/')
    cita_a_borrar = Cita.obtener_por_id(cita_id)
    if not cita_a_borrar or cita_a_borrar.autor_id != session.get('usuario_id'):
        flash("No tienes permiso para borrar esta cita.", 'error')
        return redirect('/citas')
    Cita.eliminar_cita(cita_id)
    return redirect('/citas')
# Ruta para agregar una cita a favoritos
@bp.route('/agregar_favorito/<int:cita_id>')
def agregar_favorito(cita_id):
    if 'usuario_id' not in session:
        return redirect('/')
    Favorito.agregar_favorito(session.get('usuario_id'), cita_id)
    return redirect('/citas')

@bp.route('/perfil/')
def perfil():
    #es una ruta la cual muestra el perfil de usario actual, 
    #su citas y el total de publicaciones
    if 'usuario_id' not in session:
        return redirect('/')
    usuario = Usuario.obtener_por_id(session.get('usuario_id'))
    citas_usuario = Cita.obtener_citas_por_usuario(session.get('usuario_id'))
    total_citas = len(citas_usuario)
    return


@bp.route('/')
def dashboard():
    #esta ruta muestra el dashboard con todas las citas y las favoritas del usuario
    if 'usuario_id' not in session:
        return redirect('/')
    usuario = Usuario.obtener_por_id(session.get('usuario_id'))
    citas_favoritas = Favorito.obtener_citas_favoritas_usuario(session.get('usuario_id'))
    todas_citas = Cita.obtener_todas()
    # Excluir las favoritas de la lista de todas
    ids_favoritas = {cita['id'] if isinstance(cita, dict) else cita.id for cita in citas_favoritas}
    citas_no_favoritas = [c for c in todas_citas if c.id not in ids_favoritas]

    # Agregar el nombre del autor a cada cita
    def get_autor_nombre(autor_id):
        autor = Usuario.obtener_por_id(autor_id)
        if autor:
            return f"{autor.nombre} {autor.apellido}"
        return "Desconocido"

    for cita in citas_no_favoritas:
        cita.autor = get_autor_nombre(cita.autor_id)
    for cita in citas_favoritas:
        if isinstance(cita, dict):
            cita['autor'] = get_autor_nombre(cita['autor_id'])
        else:
            cita.autor = get_autor_nombre(cita.autor_id)

    return render_template('dashboard.html', usuario=usuario, citas_favoritas=citas_favoritas, citas=citas_no_favoritas)


from base.models.cita_model import Cita
from base.models.usuario_models import Usuario
from flask import render_template, request, redirect, session, blueprint, flash



#cotrolador de citas
#todas las rutas relacionadas con la gestion de citas y favoritos.

#creamos el blueprint para agrupar las rutas de citas
bp = blueprint.Blueprint('citas', __name__, url_prefix='/citas')

bp.route('/agregar', methods=['POST'])
#ruta para agregar una nueva cita. Solo usuarios autentificados pueden agregar.
#Valida la cita y muestra si es necesario.
def agregar_cita():
    if 'usuario_id' not in session:
        return redirect('/')
    if not Cita.validar_cita(request.form):
        return redirect('/')
    data = {
         'cita': request.form['cita'],
        'autor_id': session['usuario_id']
    }
    Cita.guardar_cita(data)
    return redirect('/citas')

@bp.route('/editar/<int:cita_id>')
def pagina_editor(id):
    #ruta para mostrar el formulario de edicion de una cita
    #solo el autor de la cita puede editar
    if 'usuario_id' not in session:
        return redirect('/')
    cita = Cita.obtener_por_id(id)
    if not cita or cita.autor_id != session['usuario_id']:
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
    if not cita_a_editar or cita_a_editar.autor_id != session['usuario_id']:
        flash("No tienes permiso para editar esta cita.", 'error')
        return redirect('/citas')
    if not Cita.validar_cita(request.form):
        return redirect(f"/citas/editar/{request.form['id']}")
    Cita.actualizar_cita(request.form)
    return redirect('/citas')

@bp.route('/borrar/<int:cita_id>')
def borrar_cita(id):
    #ruta para borrar una cita
    #solo el autor puede borrar su cita
    if 'usuario_id' not in session:
        return redirect('/')
    cita_a_borrar = Cita.obtener_por_id(id)
    if not cita_a_borrar or cita_a_borrar.autor_id != session['usuario_id']:
        flash("No tienes permiso para borrar esta cita.", 'error')
        return redirect('/citas')
    Cita.eliminar_cita(id)
    return redirect('/citas')

@bp.route('/perfil/')
def perfil():
    #es una ruta la cual muestra el perfil de usario actual, 
    #su citas y el total de publicaciones
    if 'usuario_id' not in session:
        return redirect('/')
    usuario = Usuario.obtener_por_id(session['usuario_id'])
    citas_usuario = Cita.obtener_citas_por_usuario(session['usuario_id'])
    total_citas = len(citas_usuario)
    return

@bp.route('/')
def dashboard():
    #esta ruta muestra el dashboard con todas las citas y las favoritas del usuario
    if 'usuario_id' not in session:
        return redirect('/')
    usuario = Usuario.obtener_por_id(session['usuario_id'])
    return render_template('dashboard.html', usuario=usuario)


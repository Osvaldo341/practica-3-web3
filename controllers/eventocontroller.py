from flask import Blueprint, render_template, request, redirect, url_for
from models.evento import Evento, db

evento_bp = Blueprint('evento', __name__)

# READ - Listar eventos
@evento_bp.route('/')
def index():
    eventos = Evento.query.all()
    return render_template('index.html', eventos=eventos)

# CREATE - Agregar nuevo evento

@evento_bp.route('/crear', methods=['GET'])
def crear():
    
    return render_template('crear.html')
# GUARDAR - Guardar nuevo evento
@evento_bp.route('/crear', methods=['POST'])
def guardar():
    nuevo = Evento(
        nombre_evento = request.form['nombre_evento'],
        fecha_evento = request.form['fecha_evento'],
        ubicacion = request.form['ubicacion'],
        capacidad_asistentes = int(request.form['capacidad_asistentes'])
    )
    
    db.session.add(nuevo)
    db.session.commit()
    return redirect(url_for('evento.index'))

# UPDATE - Editar evento
@evento_bp.route('/editar/<int:id>', methods=['GET'])
def editar(id):
    evento = Evento.query.get_or_404(id)
    
    return render_template('editar.html', evento=evento)

@evento_bp.route('/editar/<int:id>', methods=['POST'])
def actualizar(id):
    evento = Evento.query.get_or_404(id)

    evento.nombre_evento = request.form['nombre_evento']
    evento.fecha_evento = request.form['fecha_evento']
    evento.ubicacion = request.form['ubicacion']
    evento.capacidad_asistentes = int(request.form['capacidad_asistentes'])

    db.session.commit()
    return redirect(url_for('evento.index'))

# DELETE - Eliminar evento
@evento_bp.route('/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    evento = Evento.query.get_or_404(id)
    db.session.delete(evento)
    db.session.commit()

    return redirect(url_for('evento.index'))
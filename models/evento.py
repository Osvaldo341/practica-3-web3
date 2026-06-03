from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Evento(db.Model):
    __tablename__ = 'eventos' 
    # Mapeo exacto de tus campos requeridos
    id = db.Column(db.Integer, primary_key=True)
    nombre_evento = db.Column(db.String(100), nullable=False)
    fecha_evento = db.Column(db.Date, nullable=False) 
    ubicacion = db.Column(db.String(150), nullable=False)
    capacidad_asistentes = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f'<Evento {self.nombre_evento}>'
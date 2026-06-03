from flask import Flask
from config import Config
from models.evento import db
from controllers.eventocontroller import evento_bp # Cambia 'controladores' si tu archivo se llama diferente

def create_app():
    app = Flask(__name__)
    
    # Cargar configuración (asegúrate de que config.py use la BD dbflask)
    app.config.from_object(Config)
    
    # Inicializar base de datos
    db.init_app(app)
    
    # Registrar el controlador usando el nuevo blueprint de eventos
    app.register_blueprint(evento_bp)
    
    with app.app_context():
        db.create_all()
        
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
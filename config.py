import os 

class Config:
    SECRET_KEY = "Hola esta clave"

    # Cambiamos 'tienda_flask' por 'dbflask' que es tu base de datos real
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:@localhost/bdfllask'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
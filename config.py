import os
from dotenv import load_dotenv

basedir = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(basedir, '.env'))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-SIS_SISECOG'
    
    # Inteligencia Artificial
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
 
    db_url = os.environ.get('DATABASE_URL') or 'postgresql://postgres:230386@localhost:5432/SIS_SISECOG'
    # Ajuste automático para postgres:// -> postgresql:// si alguna plataforma lo requiere
    if db_url.startswith("postgres://"):
        db_url = db_url.replace("postgres://", "postgresql://", 1)
    SQLALCHEMY_DATABASE_URI = db_url

    # Solo agregamos client_encoding si es postgresql
    if 'postgresql' in db_url:
        SQLALCHEMY_ENGINE_OPTIONS = {
            "connect_args": {"client_encoding": "utf8"}
        }
    else:
        SQLALCHEMY_ENGINE_OPTIONS = {}
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Uploads
    UPLOAD_FOLDER = os.path.join(os.getcwd(), 'app/static/uploads')
    MAX_CONTENT_LENGTH = 256 * 1024 * 1024  # 256MB max (Aumentado para reportes masivos)
    MAX_FORM_MEMORY_SIZE = 256 * 1024 * 1024  # 256MB para campos de formulario (base64)
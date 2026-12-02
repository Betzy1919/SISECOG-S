import os
import sys

# Asegurar que el directorio raíz del proyecto esté en sys.path
basedir = os.path.abspath(os.path.dirname(__file__))
if basedir not in sys.path:
    sys.path.insert(0, basedir)

from app import create_app, db
from app.models.user import User
from app.models.unit import Unit
from app.models.correspondence import Correspondence
from app.models.task import Task

app = create_app()

@app.shell_context_processor
def make_shell_context():
    return {
        'db': db, 
        'User': User, 
        'Unit': Unit, 
        'Correspondence': Correspondence, 
        'Task': Task
    }

if __name__ == '__main__':
    app.run(debug=True, port=5000)

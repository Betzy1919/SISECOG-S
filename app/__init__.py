from flask import Flask, render_template
from config import Config # Importación crucial
from .extensions import db, migrate, login_manager

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    # Garantizar que el límite de carga sea lo suficientemente alto para reportes con muchas imágenes
    app.config['MAX_CONTENT_LENGTH'] = 512 * 1024 * 1024 
    
    from flask import request
    @app.before_request
    def adjust_form_limits():
        # Werkzeug tiene un límite separado para campos de texto (max_form_memory_size)
        # que suele ser de solo 500KB. Aquí lo subimos para permitir el base64 de las imágenes.
        try:
            request.max_form_memory_size = 512 * 1024 * 1024
        except Exception:
            pass

    # Inicializar extensiones
    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    # Configuración de Login
    login_manager.login_view = 'auth.login'
    login_manager.login_message = None
    
    from .models.user import User
    from .models.unit import Unit
    from .models.correspondence import Correspondence, OutgoingCorrespondence
    from .models.task import Task
    from .models.task_measure import TaskMeasure
    from .models.notification import Notification
    # from .models.role import Role # Commented until verified
    # from .models.office import Office # Commented until verified
    from .models.comment import Comment

    @login_manager.user_loader
    def load_user(user_id):
        import uuid
        try:
            if isinstance(user_id, str):
                user_id = uuid.UUID(user_id)
        except Exception:
            pass
        return User.query.get(user_id)

    # Registro de Blueprints
    from app.views.auth import bp as auth_bp
    app.register_blueprint(auth_bp)
    
    from app.views.main import bp as main_bp
    app.register_blueprint(main_bp)

    from app.views.correspondence import bp as correspondence_bp
    app.register_blueprint(correspondence_bp)

    from app.views.tasks import bp as tasks_bp
    app.register_blueprint(tasks_bp)

    from app.views.users import bp as users_bp
    app.register_blueprint(users_bp)

    from app.views.reports import bp as reports_bp
    app.register_blueprint(reports_bp)

    from app.views.notifications import bp as notifications_bp
    app.register_blueprint(notifications_bp)

    from app.views.agenda import bp as agenda_bp
    app.register_blueprint(agenda_bp)

    # Error Handlers
    @app.errorhandler(404)
    def not_found_error(error):
        return render_template('errors/404.html'), 404

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        return render_template('errors/500.html'), 500

    # Firma de Autoría y Arquitectura del Sistema (Cabecera HTTP Silenciosa)
    @app.after_request
    def inject_system_signature(response):
        response.headers['X-System-Architect'] = 'Betzabeth Viloria (@Betzy1919)'
        response.headers['X-System-Engine'] = 'SISECOG-Core-BV1919'
        return response

    return app

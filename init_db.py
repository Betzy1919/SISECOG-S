import os
from app import create_app, db
from sqlalchemy import text

app = create_app()

with app.app_context():
    print("1. Creando todas las tablas en la base de datos de PostgreSQL...")
    db.create_all()
    print("¡Tablas creadas con éxito!")

    # Verificar si el archivo datos_usuarios.sql existe y cargarlo
    sql_path = os.path.join(os.path.dirname(__file__), 'datos_usuarios.sql')
    if os.path.exists(sql_path):
        print("2. Insertando roles, unidades, coordinaciones y los 143 usuarios...")
        try:
            with open(sql_path, 'r', encoding='utf-8') as f:
                sql_script = f.read()
            
            # Ejecutar el script SQL
            with db.engine.connect() as connection:
                # Separar por punto y coma
                statements = [stmt.strip() for stmt in sql_script.split(';') if stmt.strip() and not stmt.strip().startswith('--')]
                insertados = 0
                for stmt in statements:
                    if stmt.upper() in ['BEGIN', 'COMMIT']:
                        continue
                    try:
                        connection.execute(text(stmt))
                        connection.commit()
                        insertados += 1
                    except Exception as e_stmt:
                        connection.rollback()
                        pass
            print(f"¡Carga completada! Se procesaron {insertados} registros.")
            
            # Verificación inmediata de conteo
            from app.models.user import User
            from app.models.unit import Unit
            from app.models.coordination import Coordination
            print(f"--> Total Unidades: {Unit.query.count()}")
            print(f"--> Total Coordinaciones: {Coordination.query.count()}")
            print(f"--> Total Usuarios: {User.query.count()}")
        except Exception as e:
            print(f"Aviso durante la carga de datos: {e}")
    else:
        print("Aviso: No se encontró el archivo datos_usuarios.sql")



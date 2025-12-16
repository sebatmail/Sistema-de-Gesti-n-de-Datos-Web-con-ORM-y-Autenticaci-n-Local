# datos/conexion.py (FINAL)

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session as SQLAlchemySession
from sqlalchemy.exc import SQLAlchemyError
from modelos.modelos import Base
import contextlib

# CONFIGURACIÓN CRÍTICA DE LA BASE DE DATOS
# ¡IMPORTANTE! Reemplace SU_PASS si usa una contraseña para root.
# Si root NO tiene contraseña:
DATABASE_URL = "mysql+mysqlconnector://root:@localhost:3306/eva3" 
# Si root SÍ tiene contraseña:
# DATABASE_URL = "mysql+mysqlconnector://root:SU_PASS@localhost:3306/eva3" 

# Crear el motor (engine)
motor_db = create_engine(
    DATABASE_URL,
    echo=False,
    future=True
)

# Crear la fábrica de sesiones
SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=motor_db
)

# Función para obtener la sesión (utiliza contextlib para manejo automático)
@contextlib.contextmanager
def get_db_session():
    """Proporciona un contexto de sesión de base de datos."""
    db: SQLAlchemySession = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Crear las tablas si no existen (Llamado al inicio de la aplicación)
def inicializar_db():
    try:
        Base.metadata.create_all(motor_db)
        print("📌 Base de datos sincronizada correctamente (SQLAlchemy).")
    except SQLAlchemyError as e:
        print(f"❌ ERROR CRÍTICO SQL: No se pudo conectar a la base de datos o crear las tablas.")
        print(f"   Asegúrese de que la DB 'eva3' exista y que las credenciales en 'datos/conexion.py' sean correctas.")
        print(f"   Detalle del error: {e}")
        raise
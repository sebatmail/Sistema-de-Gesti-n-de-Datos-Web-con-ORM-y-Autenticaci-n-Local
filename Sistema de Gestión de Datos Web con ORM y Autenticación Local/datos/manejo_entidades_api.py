# datos/manejo_entidades_api.py (CORREGIDO CON SQLALCHEMY ORM)

# ¡Cambiamos la importación! Ahora usamos get_db_session
from datos.conexion import get_db_session 
from modelos.modelos import Geo, Company, Address, UserAPI
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

class EntidadesAPIDB:
    """Maneja la persistencia transaccional de las entidades anidadas de la API (users, geos, etc.)."""

    def guardar_usuario_api(self, user_obj):
        """
        Guarda las estructuras anidadas (Geo, Company, Address) y luego el UserAPI 
        en una sola transacción usando el ORM.
        """
        try:
            # Usamos el gestor de contexto de SQLAlchemy para la transacción
            with get_db_session() as db:
                
                # 1. Guardar o actualizar GEO (db.merge usa la PK para decidir si insertar o actualizar)
                # NOTA: Debemos mapear los objetos *existentes* en la sesión para que las FK funcionen.
                geo_obj = db.merge(user_obj.address.geo)
                
                # 2. Guardar o actualizar COMPANY
                company_obj = db.merge(user_obj.company)

                # 3. Preparar ADDRESS con las Claves Foráneas (IDs de los objetos mergeados)
                user_obj.address.geoId = geo_obj.id
                address_obj = db.merge(user_obj.address)
                
                # 4. Preparar USERAPI con las Claves Foráneas
                user_obj.addressId = address_obj.id
                user_obj.companyId = company_obj.id
                
                # 5. Guardar o actualizar USERAPI (usa el ID de la API como PK)
                db.merge(user_obj)

                db.commit() # Confirma todos los cambios de esta transacción
                print(f"✅ Usuario API ID {user_obj.id} y sus dependencias guardados con éxito.")
                return True
        
        except IntegrityError as e:
            # Captura errores de FK o IDs duplicados
            print(f"Error (IntegrityError): Usuario API ID {user_obj.id} o estructura ya existe. {e}")
            db.rollback() 
            return False
            
        except Exception as e:
            print(f"Error desconocido en la transacción de Usuario API: {e}")
            db.rollback() 
            return False
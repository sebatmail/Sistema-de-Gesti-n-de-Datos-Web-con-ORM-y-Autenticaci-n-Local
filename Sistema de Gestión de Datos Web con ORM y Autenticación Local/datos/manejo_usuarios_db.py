# datos/manejo_usuarios_db.py (FINAL CON MÉTODOS DE AUTENTICACIÓN Y API)

from datos.conexion import get_db_session 
from modelos.modelos import UserAPI, UserLocal, Address 
from sqlalchemy.orm import joinedload
from sqlalchemy import select

class UsuariosDB:
    """
    Maneja la persistencia de UsuariosAPI y sus estructuras anidadas (Opción 7), 
    así como la persistencia de la Autenticación Local (UserLocal) (Opciones 1 y 2).
    """
    
    # =======================================================
    # 1. MÉTODOS PARA AUTENTICACIÓN LOCAL (UserLocal)
    # =======================================================
    
    def registrar_usuario_local(self, user_local_obj):
        """Guarda un nuevo objeto UserLocal en la DB. (Opción 1)"""
        try:
            with get_db_session() as db:
                db.add(user_local_obj)
                db.commit()
                return True
        except Exception as e:
            # Error de integridad (usuario o email duplicado)
            print(f"Error al registrar usuario local: {e}")
            return False

    def obtener_usuario_por_username(self, username):
        """
        Busca un UserLocal por su nombre de usuario. (Opción 2)
        @return: Objeto UserLocal si se encuentra, None si no.
        """
        try:
            with get_db_session() as db:
                # Consulta para buscar el usuario por el campo 'usuario' (username)
                user = db.query(UserLocal).filter(UserLocal.usuario == username).first()
                return user
        except Exception as e:
            print(f"Error al buscar usuario por username: {e}")
            return None
    
    
    # =======================================================
    # 2. MÉTODOS PARA CARGA DE API (UserAPI)
    # =======================================================
    
    def guardar_usuarios(self, lista_users):
        """Guarda una lista de objetos UserAPI (y sus dependencias). (Opción 7)"""
        usuarios_guardados = 0
        try:
            with get_db_session() as db: 
                for user_obj in lista_users:
                    # Merge para guardar UserAPI y las estructuras anidadas en cascada
                    db.merge(user_obj) 
                    usuarios_guardados += 1
                
                db.commit()
                print(f"✅ Se han guardado/actualizado {usuarios_guardados} usuarios y estructuras.")
                return usuarios_guardados
        
        except Exception as e:
            print(f"❌ Error al guardar usuarios y estructuras (SQLAlchemy): {e}")
            return 0

    def obtener_usuarios_con_estructuras(self):
        """Consulta todos los UserAPI cargados, incluyendo sus relaciones. (Verificación Opción 7)"""
        try:
            with get_db_session() as db:
                # Usamos joinedload para traer las relaciones en una sola consulta
                resultados = db.query(UserAPI).options(
                    joinedload(UserAPI.address).joinedload(Address.geo),
                    joinedload(UserAPI.company)
                ).all()

                lista_usuarios = []
                for user in resultados:
                    lista_usuarios.append({
                        "id": user.id,
                        "name": user.name,
                        "username": user.username,
                        "email": user.email,
                        "city": user.address.city if user.address else 'N/A',
                        "company_name": user.company.name if user.company else 'N/A',
                        "geo_lat": user.address.geo.lat if user.address and user.address.geo else 'N/A'
                    })
                return lista_usuarios
        except Exception as e:
            print(f"❌ Error al obtener usuarios y estructuras de la DB: {e}")
            return []
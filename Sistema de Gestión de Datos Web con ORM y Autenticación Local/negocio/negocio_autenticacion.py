# negocio/negocio_autenticacion.py (FINAL Y CORREGIDO)

import bcrypt
from datos.manejo_usuarios_db import UsuariosDB
from modelos.modelos import UserLocal

class AutenticacionNegocio:
    """
    Gestiona la lógica de negocio para el registro y login de usuarios locales.
    """
    
    def __init__(self):
        # Utiliza la misma clase que maneja la persistencia de usuarios (ahora corregida)
        self.db_service = UsuariosDB() 

    def registrar_usuario(self, nombre, usuario, email, password):
        """
        Registra un nuevo usuario en la DB local (tabla 'usuarios').
        """
        # 1. Generar salt y hash
        salt = bcrypt.gensalt()
        # La contraseña debe estar en bytes para bcrypt
        password_bytes = password.encode('utf-8')
        contrasena_hash = bcrypt.hashpw(password_bytes, salt)
        
        # 2. Crear objeto ORM UserLocal
        nuevo_usuario = UserLocal(
            nombre=nombre,
            usuario=usuario,
            email=email,
            # Guardamos el hash y el salt como strings (decodificando de bytes)
            contrasena_hash=contrasena_hash.decode('utf-8'),
            contrasena_salt=salt.decode('utf-8')
        )
        
        # 3. Intentar guardar en la DB
        return self.db_service.registrar_usuario_local(nuevo_usuario)


    def login_usuario(self, usuario, password):
        """
        Verifica las credenciales del usuario contra la DB local.
        """
        # 1. Obtener objeto UserLocal de la DB
        user_obj = self.db_service.obtener_usuario_por_username(usuario)
        
        if not user_obj:
            print("❌ Usuario no encontrado.")
            return False

        # 2. **CORRECCIÓN CRÍTICA:** Acceder a los atributos con notación de punto (dot notation)
        # El objeto user_obj es una instancia del ORM (no un diccionario)
        
        try:
            stored_hash = user_obj.contrasena_hash.encode('utf-8')
            password_bytes = password.encode('utf-8')
            
            # 3. Verificar contraseña
            if bcrypt.checkpw(password_bytes, stored_hash):
                print(f"✅ Login exitoso. ¡Bienvenido, {user_obj.nombre}!")
                return True
            else:
                print("❌ Contraseña incorrecta.")
                return False
                
        except Exception as e:
            print(f"❌ Error al procesar la contraseña: {e}")
            return False
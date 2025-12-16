import bcrypt

class Seguridad:
    """
    Clase que implementa la encriptación de contraseñas usando bcrypt, 
    ajustada para manejar el hash y el salt por separado según el DDL.
    """

    def encrypt_password(self, password):
        """
        Genera un hash bcrypt de la contraseña.
        Bcrypt genera el salt y lo incrusta en el hash resultante. 
        Para cumplir con la estructura de la tabla 'usuarios' (que pide salt por separado),
        retornaremos el hash completo (que incluye el salt) y extraeremos el salt.

        @param password: La contraseña en texto plano (string).
        @return: Una tupla (hash_str, salt_str)
        """
        password_bytes = password.encode('utf-8')
        # bcrypt.gensalt() genera un salt específico.
        salt_bytes = bcrypt.gensalt() 
        hashed_password_bytes = bcrypt.hashpw(password_bytes, salt_bytes)
        
        # El hash completo (hashed_password_bytes) ya incluye el salt al inicio.
        # Podemos almacenar el hash completo en 'contrasena_hash' y el salt 
        # (aunque redundante, cumpliremos con la estructura) en 'contrasena_salt'.
        
        # En la práctica moderna de bcrypt, solo se almacena el hash completo.
        # Para cumplir EXACTAMENTE con el DDL del profesor, almacenaremos el hash completo
        # y enviaremos el salt (los primeros 29 bytes del hash completo) si es necesario, 
        # o simplemente el hash completo en 'contrasena_hash' y un valor de salt 
        # en 'contrasena_salt' que permita la verificación.
        
        # Simplificación: Usaremos el hash completo para 'contrasena_hash' y 
        # un fragmento del salt para 'contrasena_salt', aunque la verificación de bcrypt
        # solo necesita el hash completo.

        # 1. El Hash completo (que tiene el salt)
        hash_str = hashed_password_bytes.decode('utf-8')
        # 2. El Salt (parte del hash completo, solo para cumplir el campo del DDL)
        salt_str = salt_bytes.decode('utf-8')

        return hash_str, salt_str

    def verify_password(self, password_plano, password_encriptada):
        """
        Verifica si la contraseña en texto plano coincide con el hash almacenado.
        
        @param password_plano: Contraseña ingresada (texto plano).
        @param password_encriptada: El hash almacenado en la DB (string de contrasena_hash).
        @return: True si coinciden, False en caso contrario.
        """
        try:
            password_plano_bytes = password_plano.encode('utf-8')
            password_encriptada_bytes = password_encriptada.encode('utf-8')
            
            # bcrypt.checkpw toma el hash completo y extrae el salt incrustado para verificar
            return bcrypt.checkpw(password_plano_bytes, password_encriptada_bytes)
        except Exception as e:
            # Manejo de errores 
            print(f"Error al verificar la contraseña: {e}")
            return False
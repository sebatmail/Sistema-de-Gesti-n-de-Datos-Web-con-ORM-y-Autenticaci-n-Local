# main.py (FINAL)

import sys 
from negocio.negocio_autenticacion import AutenticacionNegocio
from negocio.negocio_posts import PostsNegocio
from negocio.negocio_usuarios import UsuariosAPINegocio 
from pwinput import pwinput
from datos.conexion import inicializar_db

class MenuPrincipal:
    def __init__(self):
        self.setup_db() 
        
        # Inicialización de Capas de Negocio
        self.auth_negocio = AutenticacionNegocio()
        self.posts_negocio = PostsNegocio()
        self.usuarios_api_negocio = UsuariosAPINegocio()
        self.is_logged_in = False

    def setup_db(self):
        """Llama a la función para crear las tablas del ORM si no existen."""
        print("\n--- INICIALIZANDO BASE DE DATOS ---")
        try:
            inicializar_db() 
        except Exception as e:
            # Si la DB no inicia, el programa no puede continuar
            print(f"\n❌ El programa se detiene debido al error de conexión/DB: {e}")
            sys.exit(1)
        print("----------------------------------\n")

    def mostrar_menu(self):
        print("\n==============================================")
        print("        🌐 API MANAGE - Evaluación U3 POO        ")
        print("==============================================")
        print("1. Registrar Nuevo Usuario")
        print("2. Login de Usuario")
        
        if self.is_logged_in:
            print("\n--- Operaciones CRUD y Datos (Requiere Login) ---")
            print("3. Obtener y Guardar Posts de la API (GET)")
            print("4. Crear Nuevo Post en API (POST)")
            print("5. Actualizar Post en API (PUT)")
            print("6. Eliminar Post en API (DELETE)")
            print("7. Cargar Usuarios y Estructuras API")
            print("8. Logout")
        
        print("0. Salir")
        print("==============================================")

    def ejecutar_opcion(self, opcion):
        if opcion == '1':
            self._registro_usuario()
        elif opcion == '2':
            self._login_usuario()
        elif self.is_logged_in and opcion == '3':
            self.posts_negocio.obtener_y_guardar_posts()
        elif self.is_logged_in and opcion == '4':
            self._crear_post()
        elif self.is_logged_in and opcion == '5':
            self._actualizar_post()
        elif self.is_logged_in and opcion == '6':
            self._eliminar_post()
        elif self.is_logged_in and opcion == '7':
            self.usuarios_api_negocio.obtener_y_guardar_usuarios()
        elif self.is_logged_in and opcion == '8':
            self._logout()
        elif opcion == '0':
            print("Saliendo de la aplicación. ¡Adiós!")
            return False
        else:
            print("Opción no válida o requiere inicio de sesión.")
        return True

    # --- Implementaciones de las Operaciones del Menú ---
    
    def _registro_usuario(self):
        print("\n--- REGISTRO DE USUARIO ---")
        nombre = input("Ingrese Nombre completo: ")
        usuario = input("Ingrese Nombre de Usuario (Login): ")
        email = input("Ingrese Email: ")
        password = pwinput(prompt="Ingrese Contraseña: ", mask="*")
        
        if self.auth_negocio.registrar_usuario(nombre, usuario, email, password):
            print("✅ Registro completado con éxito. Ahora puede iniciar sesión.")
        else:
            print("❌ Registro fallido. El usuario o email ya existe.")

    def _login_usuario(self):
        print("\n--- LOGIN DE USUARIO ---")
        usuario = input("Ingrese Nombre de Usuario: ")
        password = pwinput(prompt="Ingrese Contraseña: ", mask="*")
        
        if self.auth_negocio.login_usuario(usuario, password):
            self.is_logged_in = True
            print("Acceso a la APP concedido.")
        else:
            print("Inténtelo de nuevo.")

    def _logout(self):
        self.is_logged_in = False
        print("Sesión cerrada correctamente.")

    def _crear_post(self):
        print("\n--- CREAR POST (POST) ---")
        title = input("Ingrese el título del nuevo Post: ")
        body = input("Ingrese el cuerpo del Post: ")
        user_id = 1 
        self.posts_negocio.crear_post_api(title, body, user_id)

    def _actualizar_post(self):
        print("\n--- ACTUALIZAR POST (PUT) ---")
        post_id = input("Ingrese el ID del Post a actualizar (Ej: 1): ")
        title = input("Ingrese el NUEVO título: ")
        body = input("Ingrese el NUEVO cuerpo: ")
        
        try:
            post_id = int(post_id)
            self.posts_negocio.actualizar_post_api(post_id, title, body)
        except ValueError:
            print("ID de Post inválido.")

    def _eliminar_post(self):
        print("\n--- ELIMINAR POST (DELETE) ---")
        post_id = input("Ingrese el ID del Post a eliminar (Ej: 1): ")
        
        try:
            post_id = int(post_id)
            self.posts_negocio.eliminar_post_api(post_id)
        except ValueError:
            print("ID de Post inválido.")


if __name__ == "__main__":
    try:
        app = MenuPrincipal()
        ejecutando = True
        while ejecutando:
            app.mostrar_menu()
            opcion = input("Seleccione una opción: ")
            ejecutando = app.ejecutar_opcion(opcion)
    except Exception as e:
        print(f"\n❌ ERROR FATAL EN LA EJECUCIÓN: {e}")
        sys.exit(1)
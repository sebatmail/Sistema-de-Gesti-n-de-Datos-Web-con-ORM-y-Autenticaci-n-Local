# negocio/negocio_usuarios.py (CÓDIGO FINAL Y COMPLETO)

from servicios.api_service import APIService
from datos.manejo_usuarios_db import UsuariosDB 
from modelos.modelos import UserAPI, Address, Company, Geo 
import json 

class UsuariosAPINegocio:
    """
    Gestiona la lógica de negocio para la obtención, procesamiento y persistencia 
    de Usuarios y sus estructuras anidadas.
    """
    
    def __init__(self):
        # ¡CORRECCIÓN DEL ERROR!: Inicializar ambas capas
        self.api_service = APIService() 
        self.db_service = UsuariosDB() 

    # --- Opción 7: Cargar Usuarios y Estructuras ---
    def obtener_y_guardar_usuarios(self):
        print("\n--- Obteniendo y Guardando Usuarios de la API (/users) ---")
        
        data_json = self.api_service.get_data('/users')
        
        if not data_json:
            print("No se pudieron obtener datos de usuarios de la API.")
            return

        users_a_guardar = []
        
        for item in data_json:
            username = item.get('username', 'N/A')
            try:
                # 1. Mapear Estructuras Anidadas
                geo_data = item['address']['geo']
                geo_obj = Geo(lat=geo_data['lat'], lng=geo_data['lng'])
                
                company_data = item['company']
                company_obj = Company(
                    name=company_data['name'], 
                    catchPhrase=company_data['catchPhrase'], 
                    bs=company_data['bs']
                )

                address_data = item['address']
                address_obj = Address(
                    street=address_data['street'], 
                    suite=address_data['suite'], 
                    city=address_data['city'], 
                    zipcode=address_data['zipcode'],
                    geo=geo_obj 
                )
                
                # 2. Mapear Entidad Principal (UserAPI)
                user_obj = UserAPI(
                    id=item['id'],
                    name=item['name'],
                    username=username,
                    email=item['email'],
                    phone=item['phone'],
                    website=item['website'],
                    address=address_obj, 
                    company=company_obj 
                )
                
                users_a_guardar.append(user_obj)
                
            except Exception as e:
                print(f"Error al procesar o guardar el usuario {username}: {e}")
                continue

        # 3. Persistencia en DB local
        count = self.db_service.guardar_usuarios(users_a_guardar)
        
        print(f"Proceso completado. Usuarios de la API guardados en DB: {count}")

        # 4. Verificación (Muestra de datos guardados)
        self.verificar_usuarios_guardados(count)
        
        return count
        
    def verificar_usuarios_guardados(self, count):
        """
        Consulta la DB local y muestra AHORA TODOS los usuarios y sus estructuras.
        """
        if count == 0:
            return

        usuarios = self.db_service.obtener_usuarios_con_estructuras()
        
        if usuarios:
            print(f"\n✅ Verificación local exitosa. Usuarios encontrados: {len(usuarios)}.")
            print("Detalle de TODOS los datos anidados de la API cargados:")
            
            # --- ¡CORRECCIÓN CLAVE AQUÍ! ---
            # Cambiamos usuarios[:3] por simplemente 'usuarios'
            for user in usuarios: 
                print(f"   [ID: {user['id']} - {user['username']} ({user['name']})]")
                print(f"      -> Ciudad: {user['city']} | Latitud: {user['geo_lat']}")
                print(f"      -> Compañía: {user['company_name']}")
                print("   " + "-"*30) # Separador para mejor lectura
        else:
            print("\n❌ Error: No se pudieron obtener usuarios de la DB local para verificación.")
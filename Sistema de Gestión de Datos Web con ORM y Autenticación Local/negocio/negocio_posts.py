# negocio/negocio_posts.py (FINAL)

from servicios.api_service import APIService
from datos.manejo_posts_db import PostsDB
from modelos.modelos import Post
import json 

class PostsNegocio:
    """Gestiona la lógica de negocio para Posts (Carga y CRUD)."""
    
    def __init__(self):
        self.api_service = APIService()
        self.db_service = PostsDB()

    # --- Punto 3: Solicitud Obtención de Datos (GET) y Almacenamiento ---
    def obtener_y_guardar_posts(self):
        print("\n--- 3. Solicitando datos 'posts' de la API (GET) ---")
        
        data_json = self.api_service.get_data('/posts')
        
        if not data_json:
            print("No se pudieron obtener datos de la API.")
            return

        lista_posts = []
        for item in data_json:
            try:
                post = Post(
                    userId=item.get('userId'),
                    id=item.get('id'),
                    title=item.get('title'),
                    body=item.get('body')
                )
                lista_posts.append(post)
            except Exception as e:
                print(f"Error al mapear un post: {e}")
                continue 

        if not lista_posts:
            print("No hay posts válidos para guardar.")
            return

        print(f"Posts obtenidos y procesados: {len(lista_posts)}.")

        # Persistencia en DB local
        self.db_service.guardar_posts(lista_posts)

        # Consulta a DB para verificar
        self.verificar_posts_guardados()
        
        print("Operación GET/Almacenamiento finalizada.")
    
    def verificar_posts_guardados(self):
        """Método auxiliar para llamar a la DB y mostrar una muestra."""
        datos_insertados = self.db_service.obtener_posts() 
        
        if datos_insertados:
            print(f"✅ Consulta a DB local exitosa. Se encontraron {len(datos_insertados)} posts.")
            print("Muestra de datos verificados en DB local (primeros 3):")
            for post in datos_insertados[:3]:
                # Se muestra solo 'id' y 'title' (Opción 3 ya verificada)
                print(f" - ID API: {post['id']}, Título: {post['title'][:50]}") 
        else:
            print("No se pudieron obtener posts de la DB local para verificación.")


    # --- Punto 4, 5, 6 (Métodos CRUD) ---
    def crear_post_api(self, title, body, user_id):
        print("\n--- 4. Creando nuevo Post mediante API (POST) ---")
        new_post_data = {"title": title, "body": body, "userId": user_id}
        # CORRECCIÓN: Llamada a post_data
        respuesta = self.api_service.post_data('/posts', new_post_data) 
        if respuesta:
            print(f"✅ POST exitoso. La API retornó la respuesta con nuevo ID: {respuesta.get('id')}")
            return True
        else:
            print("❌ POST fallido. Revisar logs de errores HTTP.")
            return False

    def actualizar_post_api(self, post_id, title, body):
        print(f"\n--- 5. Actualizando Post ID {post_id} mediante API (PUT) ---")
        updated_post_data = {"id": int(post_id), "title": title, "body": body, "userId": 1}
        # CORRECCIÓN: Llamada a put_data
        respuesta = self.api_service.put_data(f'/posts/{post_id}', updated_post_data) 
        if respuesta:
            print(f"✅ PUT exitoso para el Post ID {post_id}. Respuesta 200 recibida.")
            return True
        else:
            print("❌ PUT fallido. Revisar logs de errores HTTP.")
            return False

    def eliminar_post_api(self, post_id):
        print(f"\n--- 6. Eliminando Post ID {post_id} mediante API (DELETE) ---")
        # CORRECCIÓN: Llamada a delete_data
        es_eliminado = self.api_service.delete_data(f'/posts/{post_id}') 
        if es_eliminado:
            print(f"✅ DELETE exitoso para el Post ID {post_id}. Respuesta 200/204 recibida.")
            return True
        else:
            print("❌ DELETE fallido. Revisar logs de errores HTTP.")
            return False
            
    def obtener_posts(self):
        return self.db_service.obtener_posts()
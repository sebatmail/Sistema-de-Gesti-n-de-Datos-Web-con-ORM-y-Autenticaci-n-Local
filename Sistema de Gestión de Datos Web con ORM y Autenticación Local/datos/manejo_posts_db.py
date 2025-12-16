# datos/manejo_posts_db.py (FINAL)

from datos.conexion import get_db_session 
from modelos.modelos import Post

class PostsDB:
    """Maneja la persistencia de la tabla 'posts' usando SQLAlchemy ORM."""

    def guardar_posts(self, lista_posts):
        """Guarda una lista de objetos Post en la tabla 'posts' usando merge."""
        posts_procesados = 0
        try:
            with get_db_session() as db: 
                for post_obj in lista_posts:
                    db.merge(post_obj) 
                    posts_procesados += 1
                
                db.commit()
                return posts_procesados
        
        except Exception as e:
            print(f"Error al insertar posts (SQLAlchemy): {e}")
            return 0

    def obtener_posts(self):
        """Consulta todos los posts y los retorna como una lista de diccionarios."""
        try:
            with get_db_session() as db:
                resultados = db.query(Post).all()
                
                # Mapeamos a diccionario usando los nombres de columna correctos (id, title, userId)
                lista_posts = [{
                    "id": p.id, 
                    "title": p.title, 
                    "userId": p.userId
                } for p in resultados]
                
                return lista_posts
        
        except Exception as e:
            print(f"Error al obtener posts de la DB: {e}")
            return []
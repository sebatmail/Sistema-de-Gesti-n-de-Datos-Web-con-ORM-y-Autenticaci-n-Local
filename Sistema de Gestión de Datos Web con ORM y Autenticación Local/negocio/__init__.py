# negocio/negocio_usuarios.py (CORRECCIÓN EN EL CONSTRUCTOR)

from servicios.api_service import APIService
from datos.manejo_usuarios_db import UsuariosDB # Importación necesaria
from modelos.modelos import UserAPI, Address, Company, Geo 
import json 

class UsuariosAPINegocio:
    """
    Gestiona la lógica de negocio para la obtención, procesamiento y persistencia 
    de Usuarios y sus estructuras anidadas.
    """
    
    def __init__(self):
        # ❌ ESTAS LÍNEAS FALTABAN O ESTABAN MAL ESCRITAS
        self.api_service = APIService() 
        self.db_service = UsuariosDB() # <--- ¡CORRECCIÓN CLAVE!
        
    # El resto de la clase, incluyendo obtener_y_guardar_usuarios, sigue...
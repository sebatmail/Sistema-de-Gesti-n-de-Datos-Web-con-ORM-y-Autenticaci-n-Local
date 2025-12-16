# servicios/api_service.py (FINAL)

import requests

# La URL base de la API de jsonplaceholder
API_BASE_URL = "https://jsonplaceholder.typicode.com" 

class APIService:
    """
    Clase para manejar las operaciones HTTP con la API de JSONPlaceholder.
    Implementa GET, POST, PUT y DELETE con manejo de errores HTTP (4xx, 5xx).
    """

    def __init__(self):
        self.base_url = API_BASE_URL

    # --- 1. SOLICITUD GET (Lectura) ---
    def get_data(self, endpoint):
        """ Realiza una solicitud GET a la API (usada para /posts y /users). """
        url = f"{self.base_url}{endpoint}"
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status() 
            return response.json()
        except requests.exceptions.HTTPError as e:
            print(f"❌ Error HTTP al solicitar {url}: {response.status_code} - {e}")
            return None
        except requests.exceptions.RequestException as e:
            print(f"❌ Error de conexión o timeout: {e}")
            return None

    # --- 2. SOLICITUD POST (Creación) ---
    def post_data(self, endpoint, data):
        """ Realiza una solicitud POST. """
        url = f"{self.base_url}{endpoint}"
        try:
            response = requests.post(url, json=data)
            response.raise_for_status() 
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"❌ Error al crear recurso en la API ({url}): {e}")
            return None

    # --- 3. SOLICITUD PUT (Actualización) ---
    def put_data(self, endpoint, data):
        """ Realiza una solicitud PUT. """
        url = f"{self.base_url}{endpoint}"
        try:
            response = requests.put(url, json=data)
            response.raise_for_status() 
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"❌ Error al actualizar recurso en la API ({url}): {e}")
            return None
            
    # --- 4. SOLICITUD DELETE (Eliminación) ---
    def delete_data(self, endpoint):
        """ Realiza una solicitud DELETE. """
        url = f"{self.base_url}{endpoint}"
        try:
            response = requests.delete(url, timeout=10)
            response.raise_for_status()
            # Retorna True si el status code es 200 o 204
            return response.status_code in [200, 204]
        except requests.exceptions.RequestException as e:
            print(f"❌ Error al eliminar recurso en la API ({url}): {e}")
            return False
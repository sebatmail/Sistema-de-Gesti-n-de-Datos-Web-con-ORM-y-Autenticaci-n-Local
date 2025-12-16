from decouple import config

# Configuración de la Base de Datos (ajustar a sus credenciales)
DB_HOST = config('DB_HOST', default='localhost')
DB_USER = config('DB_USER', default='root')
DB_PASSWORD = config('DB_PASSWORDev', default='') # ¡Usar la suya!
DB_NAME = config('DB_NAME', default='eva3')
DB_PORT = config('DB_PORT', default='3306')

# Opcional: Se pueden agregar otras constantes aquí
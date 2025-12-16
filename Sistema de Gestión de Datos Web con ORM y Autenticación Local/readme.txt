Este proyecto implementa una solución full-stack en Python para gestionar datos consumidos de una API REST (JSONPlaceholder), utilizando un enfoque de Arquitectura de Tres Capas (Negocio, Servicio, Datos).

Características Clave:

Conexión y ORM: Persistencia de datos en MySQL utilizando SQLAlchemy, incluyendo el mapeo de relaciones complejas (uno a muchos) y la carga en cascada (UserAPI, Address, Company, Geo).

CRUD Remoto: Manejo completo de las operaciones POST, PUT, GET, y DELETE a la API.

Seguridad: Sistema de autenticación de usuarios local con hashing de contraseñas (bcrypt).

Tecnologías: Python, SQLAlchemy ORM, MySQL, requests.

Entidades a Modelar (y sus Endpoints):

Entidad Principal para Login/Registro: users

Endpoint: https://jsonplaceholder.typicode.com/users

Entidad Principal para CRUD (Datos): posts

Endpoint: https://jsonplaceholder.typicode.com/posts
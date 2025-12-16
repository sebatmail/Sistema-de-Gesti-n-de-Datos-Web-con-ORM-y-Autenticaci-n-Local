-- #######################################################
-- DDL_USUARIOS.SQL: TABLA DE AUTENTICACIÓN LOCAL (LOGIN/REGISTRO)
-- #######################################################

-- Tabla USUARIOS: Utilizada EXCLUSIVAMENTE para el Login y Registro de la aplicación.
CREATE TABLE IF NOT EXISTS usuarios(
    id INTEGER AUTO_INCREMENT,
    nombre VARCHAR(30) NOT NULL,
    usuario VARCHAR(15) NOT NULL UNIQUE, -- Requerido para la autenticación
    email VARCHAR(255) NOT NULL UNIQUE, 
    
    -- Campos de seguridad para el requisito de encriptación (bcrypt)
    contrasena_hash VARCHAR(255) NOT NULL, 
    contrasena_salt VARCHAR(255) NOT NULL,

    CONSTRAINT pk_usuarios PRIMARY KEY (id)
);
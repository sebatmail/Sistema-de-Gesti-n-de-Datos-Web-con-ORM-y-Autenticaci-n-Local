-- #######################################################
-- DDL_2_API.SQL: ENTIDADES RELACIONALES (USERS, POSTS, COMMENTS)
-- #######################################################

-- Tabla USERS: Almacena los datos de los usuarios traídos de la API.
CREATE TABLE IF NOT EXISTS users(
    id INTEGER AUTO_INCREMENT,
    name VARCHAR(30) NOT NULL,
    username VARCHAR(15) NOT NULL,
    email VARCHAR(255) NOT NULL,
    phone VARCHAR(25) NOT NULL,
    website VARCHAR(255) NOT NULL,
    addressId INTEGER NOT NULL,
    companyId INTEGER NOT NULL,

    CONSTRAINT pk_users PRIMARY KEY (id),
    CONSTRAINT fk_users_addresses FOREIGN KEY (addressId)
    REFERENCES addresses(id),
    CONSTRAINT fk_users_companies FOREIGN KEY (companyId)
    REFERENCES companies(id)
);

-- Tabla POSTS: Almacena las publicaciones traídas de la API.
CREATE TABLE IF NOT EXISTS posts(
    id INTEGER AUTO_INCREMENT,
    title VARCHAR(50) NOT NULL,
    body VARCHAR(255) NOT NUll,
    userId INTEGER NOT NULL, -- Clave Foránea a la tabla 'users'

    CONSTRAINT pk_posts PRIMARY KEY (id),
    CONSTRAINT fk_posts_users FOREIGN KEY (userId) 
    REFERENCES users(id)
);

-- Tabla COMMENTS: Almacena los comentarios traídos de la API.
CREATE TABLE IF NOT EXISTS comments(
    id INTEGER NOT NULL AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    email VARCHAR(255) NOT NULL,
    body VARCHAR(255) NOT NULL,
    postId INTEGER NOT NULL, -- Clave Foránea a la tabla 'posts'

    CONSTRAINT pk_comments PRIMARY KEY (id),
    CONSTRAINT fk_comments_posts FOREIGN KEY (postId) REFERENCES posts(id)
);
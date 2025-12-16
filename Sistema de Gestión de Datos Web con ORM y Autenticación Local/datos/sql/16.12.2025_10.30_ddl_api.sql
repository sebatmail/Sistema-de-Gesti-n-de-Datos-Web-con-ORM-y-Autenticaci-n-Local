-- #######################################################
-- DDL_API.SQL: ESTRUCTURAS ANIDADAS (GEOS, COMPANIES, ADDRESSES)
-- #######################################################

-- 1. Tabla GEO (Ubicación Geográfica anidada en Address)
CREATE TABLE IF NOT EXISTS geos(
    id INTEGER AUTO_INCREMENT,
    lat DECIMAL(10, 8) NOT NULL,
    lng DECIMAL(11, 8) NOT NULL,

    CONSTRAINT pk_geos PRIMARY KEY (id)
);

-- 2. Tabla COMPANIES (Información de la empresa anidada en User)
CREATE TABLE IF NOT EXISTS companies(
    id INTEGER AUTO_INCREMENT,
    name VARCHAR(30) NOT NULL,
    catchPhrase VARCHAR(255) NOT NULL,
    bs VARCHAR(100) NOT NULL,

    CONSTRAINT pk_companies PRIMARY KEY (id)
);

-- 3. Tabla ADDRESSES (Dirección anidada en User)
CREATE TABLE IF NOT EXISTS addresses(
    id INTEGER AUTO_INCREMENT,
    street VARCHAR(30) NOT NULL,
    suite VARCHAR(15) NOT NULL,
    city VARCHAR(20) NOT NULL,
    zipcode VARCHAR(15) NOT NULL,
    geoId INTEGER NOT NULL,

    CONSTRAINT pk_addresses PRIMARY KEY (id),
    CONSTRAINT fk_addresses_geos FOREIGN KEY (geoId)
    REFERENCES geos(id)
);
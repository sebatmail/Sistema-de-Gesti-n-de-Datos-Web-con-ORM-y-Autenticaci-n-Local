# modelos/modelos.py (FINAL)

from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, DECIMAL, ForeignKey, Text, Index
from sqlalchemy.orm import relationship

# Definición de la clase base para el ORM
Base = declarative_base() 

# =========================================================
# 1. CLASES DE ESTRUCTURAS ANIDADAS 
# =========================================================

class Geo(Base):
    """Mapea la tabla 'geos'. Contiene coordenadas de la dirección."""
    __tablename__ = 'geos'
    id = Column(Integer, primary_key=True)
    lat = Column(DECIMAL(10, 8), nullable=False)
    lng = Column(DECIMAL(11, 8), nullable=False)
    
    addresses = relationship("Address", back_populates="geo")

class Company(Base):
    """Mapea la tabla 'companies'."""
    __tablename__ = 'companies'
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    catchPhrase = Column(String(255), nullable=False)
    bs = Column(String(100), nullable=False)

    users = relationship("UserAPI", back_populates="company")

class Address(Base):
    """Mapea la tabla 'addresses'."""
    __tablename__ = 'addresses'
    id = Column(Integer, primary_key=True)
    street = Column(String(50), nullable=False)
    suite = Column(String(15), nullable=False)
    city = Column(String(50), nullable=False)
    zipcode = Column(String(15), nullable=False)
    
    geoId = Column(Integer, ForeignKey('geos.id'), nullable=False)
    geo = relationship("Geo", back_populates="addresses")

    users = relationship("UserAPI", back_populates="address")


# =========================================================
# 2. CLASE DE AUTENTICACIÓN LOCAL 
# =========================================================

class UserLocal(Base):
    """Mapea la tabla 'usuarios' para el Login/Registro local."""
    __tablename__ = 'usuarios'
    
    id = Column(Integer, primary_key=True)
    nombre = Column(String(50), nullable=False)
    usuario = Column(String(50), nullable=False, unique=True)
    # CORRECCIÓN: Reducido a 100 para evitar error MySQL 1071
    email = Column(String(100), nullable=False, unique=True) 
    
    contrasena_hash = Column(String(255), nullable=False)
    contrasena_salt = Column(String(255), nullable=False)


# =========================================================
# 3. CLASE USER API (Tabla 'users' en SQL)
# =========================================================

class UserAPI(Base):
    """Mapea la tabla 'users'. Entidad principal cargada desde la API."""
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True) 
    name = Column(String(50), nullable=False)
    username = Column(String(50), nullable=False)
    email = Column(String(255), nullable=False)
    phone = Column(String(30), nullable=False)
    website = Column(String(255), nullable=False)
    
    addressId = Column(Integer, ForeignKey('addresses.id'), nullable=False)
    companyId = Column(Integer, ForeignKey('companies.id'), nullable=False)

    # Nota: Usamos cascade="all, delete-orphan" para que al guardar UserAPI,
    # también se guarden las estructuras anidadas (Address, Company)
    address = relationship("Address", back_populates="users", cascade="all, delete-orphan", single_parent=True)
    company = relationship("Company", back_populates="users", cascade="all, delete-orphan", single_parent=True)

    posts = relationship("Post", back_populates="author_api")


# =========================================================
# 4. CLASE POST (Tabla 'posts' en SQL)
# =========================================================

class Post(Base):
    """Mapea la tabla 'posts'. Contenido de la API (CRUD)."""
    __tablename__ = 'posts'
    
    id = Column(Integer, primary_key=True) 
    title = Column(String(100), nullable=False)
    body = Column(Text, nullable=False)
    
    userId = Column(Integer, ForeignKey('users.id'), nullable=False)
    author_api = relationship("UserAPI", back_populates="posts")
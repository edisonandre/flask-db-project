CREATE TABLE AC_PY (
    ID_AC_PY SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    direccion VARCHAR(100) NOT NULL,
    telefono VARCHAR(20) NOT NULL,  
    correo VARCHAR(100) NOT NULL,
    mensaje TEXT 
);


USE datamind_db;

CREATE TABLE IF NOT EXISTS roles (
    id_rol INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL UNIQUE,
    descripcion VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS usuarios (
    id_usuario INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(150) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    id_rol INT NOT NULL,
    estado BOOLEAN DEFAULT TRUE,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_rol) REFERENCES roles(id_rol)
);

CREATE TABLE IF NOT EXISTS clientes (
    id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(150) NOT NULL,
    documento VARCHAR(30) UNIQUE,
    correo VARCHAR(150),
    telefono VARCHAR(30),
    ciudad VARCHAR(100),
    estado BOOLEAN DEFAULT TRUE,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS categorias (
    id_categoria INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    descripcion VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS productos (
    id_producto INT AUTO_INCREMENT PRIMARY KEY,
    codigo VARCHAR(50) NOT NULL UNIQUE,
    nombre VARCHAR(150) NOT NULL,
    descripcion TEXT,
    id_categoria INT NOT NULL,
    precio DECIMAL(12,2) NOT NULL CHECK (precio >= 0),
    costo DECIMAL(12,2) NOT NULL CHECK (costo >= 0),
    estado BOOLEAN DEFAULT TRUE,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_categoria)
        REFERENCES categorias(id_categoria)
);

CREATE TABLE IF NOT EXISTS ventas (
    id_venta INT AUTO_INCREMENT PRIMARY KEY,
    id_cliente INT NOT NULL,
    id_usuario INT NOT NULL,
    fecha_venta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    total DECIMAL(14,2) NOT NULL DEFAULT 0,
    estado ENUM('PENDIENTE','COMPLETADA','ANULADA')
        DEFAULT 'PENDIENTE',
    FOREIGN KEY (id_cliente)
        REFERENCES clientes(id_cliente),
    FOREIGN KEY (id_usuario)
        REFERENCES usuarios(id_usuario)
);

CREATE TABLE IF NOT EXISTS detalle_ventas (
    id_detalle INT AUTO_INCREMENT PRIMARY KEY,
    id_venta INT NOT NULL,
    id_producto INT NOT NULL,
    cantidad INT NOT NULL CHECK (cantidad > 0),
    precio_unitario DECIMAL(12,2) NOT NULL
        CHECK (precio_unitario >= 0),
    subtotal DECIMAL(14,2)
        GENERATED ALWAYS AS
        (cantidad * precio_unitario) STORED,
    FOREIGN KEY (id_venta)
        REFERENCES ventas(id_venta),
    FOREIGN KEY (id_producto)
        REFERENCES productos(id_producto)
);

CREATE TABLE IF NOT EXISTS inventarios (
    id_inventario INT AUTO_INCREMENT PRIMARY KEY,
    id_producto INT NOT NULL UNIQUE,
    stock_actual INT NOT NULL DEFAULT 0
        CHECK (stock_actual >= 0),
    stock_minimo INT NOT NULL DEFAULT 5
        CHECK (stock_minimo >= 0),
    fecha_actualizacion TIMESTAMP
        DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (id_producto)
        REFERENCES productos(id_producto)
);

CREATE TABLE IF NOT EXISTS movimientos (
    id_movimiento INT AUTO_INCREMENT PRIMARY KEY,
    id_producto INT NOT NULL,
    tipo ENUM('ENTRADA','SALIDA') NOT NULL,
    cantidad INT NOT NULL CHECK (cantidad > 0),
    motivo VARCHAR(255),
    fecha_movimiento TIMESTAMP
        DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_producto)
        REFERENCES productos(id_producto)
);

CREATE TABLE IF NOT EXISTS predicciones (
    id_prediccion INT AUTO_INCREMENT PRIMARY KEY,
    tipo VARCHAR(100) NOT NULL,
    modelo VARCHAR(100) NOT NULL,
    valor_predicho DECIMAL(16,4),
    confianza DECIMAL(5,2)
        CHECK (confianza BETWEEN 0 AND 100),
    resultado JSON,
    fecha_prediccion TIMESTAMP
        DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS alertas (
    id_alerta INT AUTO_INCREMENT PRIMARY KEY,
    tipo VARCHAR(100) NOT NULL,
    mensaje TEXT NOT NULL,
    prioridad ENUM('BAJA','MEDIA','ALTA','CRITICA')
        DEFAULT 'MEDIA',
    estado ENUM('PENDIENTE','ATENDIDA')
        DEFAULT 'PENDIENTE',
    fecha_creacion TIMESTAMP
        DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS auditoria (
    id_auditoria INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario INT,
    accion VARCHAR(100) NOT NULL,
    modulo VARCHAR(100),
    descripcion TEXT,
    fecha_evento TIMESTAMP
        DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_usuario)
        REFERENCES usuarios(id_usuario)
);


CREATE DATABASE IF NOT EXISTS boreal CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE boreal;

CREATE TABLE IF NOT EXISTS mensajes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(150) NOT NULL,
    pais VARCHAR(80) DEFAULT '',
    telefono VARCHAR(40) DEFAULT '',
    mensaje TEXT NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

SELECT 'Base de datos y tabla creadas correctamente' AS status;

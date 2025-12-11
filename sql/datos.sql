USE pedidos_db;

SET FOREIGN_KEY_CHECKS = 0;
TRUNCATE TABLE pedidos;
TRUNCATE TABLE clientes;
SET FOREIGN_KEY_CHECKS = 1;

INSERT INTO clientes (nombre, email, telefono) VALUES
('Andrés Gómez', 'andres.gomez@email.com', '310-555-1001'),
('Carolina Méndez', 'carolina.mendez@email.com', '315-555-1002'),
('Santiago Herrera', 'santiago.herrera@email.com', '320-555-1003'),
('Valentina Rojas', 'valentina.rojas@email.com', '311-555-1004'),
('Sebastián Torres', 'sebastian.torres@email.com', '318-555-1005');

INSERT INTO pedidos (cliente_id, fecha_pedido, producto, cantidad, estado) VALUES
(1, '2024-12-05', 'Laptop HP Pavilion', 1, 'entregado'),
(2, '2024-12-07', 'Mouse Logitech MX', 2, 'procesando'),
(3, '2024-12-08', 'Teclado Mecánico RGB', 1, 'enviado'),
(4, '2024-12-09', 'Monitor LG 24 pulgadas', 1, 'pendiente'),
(5, '2024-12-10', 'Audífonos Sony WH-1000XM5', 1, 'procesando');

SELECT 'Datos insertados' AS Mensaje;
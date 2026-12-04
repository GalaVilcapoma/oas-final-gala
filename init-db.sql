CREATE SCHEMA IF NOT EXISTS usuarios_schema;
CREATE SCHEMA IF NOT EXISTS pedidos_schema;
CREATE SCHEMA IF NOT EXISTS pagos_schema;
GRANT ALL ON SCHEMA usuarios_schema TO canete;
GRANT ALL ON SCHEMA pedidos_schema TO canete;
GRANT ALL ON SCHEMA pagos_schema TO canete;

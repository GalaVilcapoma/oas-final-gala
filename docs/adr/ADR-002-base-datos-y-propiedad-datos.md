# ADR-002: Base de datos y propiedad de datos

**Estado:** Aceptado

## Contexto
El sistema necesita persistencia relacional y propiedad clara de los datos por servicio. La práctica opera en AWS `us-east-2`, región configurada en la cuenta `843012954014`, con saldo inicial verificado de 118.00 USD y 183 días restantes del plan gratuito antes del despliegue.

## Opciones evaluadas
Una base por servicio; una instancia PostgreSQL con esquemas; almacenamiento independiente NoSQL.

## Decisión
Usar RDS PostgreSQL en `us-east-2` y tres esquemas separados: `usuarios_schema`, `pedidos_schema`, `pagos_schema`. Cada servicio opera únicamente sus tablas.

## Consecuencias
Menor costo operativo de una instancia que tres RDS, con aislamiento lógico y respaldos compartidos. En una instalación real se deben configurar roles/grants de mínimo privilegio por esquema; el demo usa credenciales comunes.

## Costo
RDS pequeño 24/7 más almacenamiento/backups; la instancia compartida reduce el costo frente a tres bases administradas.

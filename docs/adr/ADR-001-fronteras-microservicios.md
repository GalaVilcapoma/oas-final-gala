# ADR-001: Fronteras de microservicios

**Estado:** Aceptado

## Contexto
CañetePedidos debe mostrar servicios independientes y una operación que atraviese más de un componente.

El despliegue de la práctica opera en AWS `us-east-2`, según la región configurada en la cuenta.

## Opciones evaluadas
Monolito Flask; tres servicios independientes; funciones serverless.

## Decisión
Separar clientes, pedidos y pagos. Pedidos orquesta por REST validación de cliente y autorización de cobro.

## Consecuencias
Despliegue y escala independientes, pero hay latencia, fallos parciales y necesidad de timeouts. La demo guarda `error_pago` si falla la autorización; compensación/reintento idempotente queda como evolución.

## Costo
Más imágenes, réplicas y llamadas que un monolito; adecuado al objetivo pedagógico, requiere dimensionamiento de EKS.
## Entorno de referencia
Despliegue de la práctica en AWS us-east-2, cuenta 843012954014, con saldo inicial verificado de 118.00 USD y 183 días restantes del plan gratuito antes de iniciar.

# Caso de negocio: CañetePedidos

## Problema y oportunidad
CañetePedidos representa una tienda y servicio de delivery local en la provincia de Cañete. Los comercios pequeños suelen recibir pedidos por llamadas o mensajería, lo que dificulta mantener un registro confiable de clientes, confirmar disponibilidad y conciliar pagos contra cada pedido. El cliente tampoco tiene una forma uniforme de conocer si su compra fue aceptada. Para el alcance de esta práctica se propone una plataforma web sencilla que registra clientes, recibe pedidos con dirección y productos, y simula la autorización de pago. El pago es demostrativo y no captura tarjetas ni realiza cargos reales.

La práctica se despliega y opera en la región AWS `us-east-2`, correspondiente a la región configurada en la cuenta, aunque el enunciado indique `us-east-1` como valor salvo indicación distinta. El saldo inicial verificado antes del despliegue fue 118.00 USD, con 183 días restantes del plan gratuito, en la cuenta `843012954014`.

La arquitectura separa las capacidades de usuarios, pedidos y pagos en APIs REST independientes. Cada servicio mantiene sus propios datos en un esquema PostgreSQL dedicado. El servicio de pedidos coordina el caso principal: comprueba que el cliente exista mediante HTTP al servicio usuarios, guarda el pedido en su esquema y solicita la autorización al servicio pagos. El resultado se refleja en el pedido. En AWS, Kubernetes/EKS permite escalar cada servicio; ALB publica las APIs y CloudFront sirve el cliente web.

## Actores y casos de uso
Actores: cliente, operador del comercio y sistema de pagos simulado.

1. Registrar cliente y consultar el listado.
2. Crear pedido con dirección; pedidos valida al cliente en usuarios.
3. Autorizar el importe simulado y confirmar el pedido, interacción pedidos → pagos.
4. Consultar pedidos y pagos registrados desde el frontend.

## Microservicios
| Servicio | Responsabilidad | Endpoints | Datos / esquema |
|---|---|---|---|
| usuarios | Alta y consulta de clientes | GET /health, GET/POST /api/usuarios | usuarios_schema.usuarios |
| pedidos | Crear, coordinar y consultar pedidos | GET /health, GET/POST /api/pedidos | pedidos_schema.pedidos |
| pagos | Simular autorización y consultar pagos | GET /health, GET/POST /api/pagos | pagos_schema.pagos |

Cada servicio usa search_path propio y no consulta tablas ajenas. La cuenta de BD compartida en el ejemplo debe limitarse por grants de esquema antes de producción.

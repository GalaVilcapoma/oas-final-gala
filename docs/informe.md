# Práctica Calificada Final S13 | AP10

**Instituto Valle Grande — Curso OAS: Orquestadores y Automatización de Software**  
**Alumno:** Anthony Cesar Gala Vilcapoma  
**Código de estudiante:** [COMPLETAR CON CÓDIGO OFICIAL]  
**Caso:** CañetePedidos

## Resumen
CañetePedidos modela una tienda de delivery local con registro de clientes, creación de pedidos y pago simulado. La solución divide esas capacidades en microservicios Flask con APIs REST, almacena los datos en esquemas PostgreSQL separados y los despliega en Kubernetes. El frontend estático usa la API; el flujo de pedidos valida al usuario y coordina la autorización simulada con pagos.

La práctica se despliega y opera en AWS `us-east-2`, conforme a la región configurada en la cuenta, en lugar de la región `us-east-1` sugerida por defecto en el enunciado. Cuenta: `843012954014`; saldo inicial verificado: **118.00 USD**, con **183 días restantes** en el plan gratuito.

## Componentes
| Componente | Tecnología / función |
|---|---|
| Web | HTML, CSS, JavaScript, S3 privado + CloudFront |
| APIs | usuarios, pedidos, pagos; Flask y PostgreSQL |
| Contenedores | Docker multi-stage, usuario no root, Compose |
| Nube | VPC, EKS, RDS, ECR, ALB, Secrets Manager |
| Operación | GitHub Actions OIDC, CloudWatch, SNS, HPA |

## Evidencias de las seis fases
### Fase 1 — Caso y diseño
[INSERTAR EVIDENCIA FASE 1]

### Fase 2 — Microservicios y API
[INSERTAR EVIDENCIA FASE 2]

### Fase 3 — Contenedores y prueba local
[INSERTAR EVIDENCIA FASE 3]

### Fase 4 — Infraestructura como código
[INSERTAR EVIDENCIA FASE 4]

### Fase 5 — Kubernetes y escalado
[INSERTAR EVIDENCIA FASE 5]

### Fase 6 — CI/CD, observabilidad y carga
[INSERTAR EVIDENCIA FASE 6]

## Resumen de decisiones (ADR)
- ADR-001: tres microservicios con pedidos como orquestador del caso de uso.
- ADR-002: PostgreSQL administrado y esquemas dedicados por servicio.
- ADR-003: frontend privado con OAC, APIs vía ALB y GitHub OIDC.

## Registro de créditos
Saldo disponible al arrancar la práctica (2026-12-04): **118.00 USD**, con **183 días restantes** en el plan gratuito de AWS. Saldo verificado antes del despliegue AP10 en la cuenta `843012954014`, región `us-east-2`. La sesión inicial comienza con 0 horas encendido; se anotarán las horas acumuladas y los créditos finales tras el cierre y la limpieza. Control: etiquetas `Proyecto = "AP10"` y `Alumno = "Gala-Anthony"`, un solo NAT Gateway y `terraform destroy` al finalizar. El detalle está en `docs/costos.md`.

## Problemas encontrados y soluciones
| Problema observado | Solución aplicada | Evidencia |
|---|---|---|
| [Completar con observación real] | [Completar] | [Adjuntar] |

## Generar PDF
Desde la raíz, con Pandoc instalado: `pandoc docs/informe.md -o docs/informe.pdf`. Sustituir campos de estudiante y evidencias antes de entregar.


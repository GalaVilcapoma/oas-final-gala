# Costos y registro de créditos

## Registro de laboratorio
La región de trabajo de la práctica es AWS `us-east-2`, conforme a la región configurada en la cuenta, aunque el enunciado sugiera `us-east-1` como valor predeterminado. Saldo verificado en la consola de AWS antes de iniciar el despliegue de la AP10: **118.00 USD** disponibles, con **183 días restantes** en el plan gratuito. Cuenta: `843012954014`; región: `us-east-2`.

| Fecha | Horas encendido | Créditos inicio | Créditos fin | Notas |
|---|---:|---:|---:|---|
| 2026-12-04 | 0 | 118.00 USD | Pendiente de registrar tras el cierre y la limpieza | Saldo inicial antes del despliegue AP10; plan gratuito: 183 días restantes; cuenta `843012954014`, región `us-east-2`. Registrar horas y saldo final al terminar. |

Control de costos: recursos etiquetados con `Proyecto = "AP10"` y `Alumno = "Gala-Anthony"`; mantener un solo NAT Gateway y ejecutar `terraform destroy` al finalizar la práctica. Registrar los créditos finales después de confirmar la limpieza.

## Estimación mensual 24/7
Estimación orientativa, región us-east-2, precios variables por región/tráfico; validar en AWS Pricing Calculator antes de aprobar presupuesto. Valores ilustrativos USD/mes, no cotización: EKS control plane ~$73; 2×t3.small ~$30–45; NAT Gateway + procesamiento ~$35–50; RDS db.t3.micro + 20 GB ~$20–30; ALB ~$20–30; CloudFront/S3 ~$1–15; CloudWatch/logs ~$5–15. Orden de magnitud: ~$184–258/mes antes de impuestos, transferencia alta y descuentos. Se configura un solo NAT Gateway para contener costos y se destruyen los recursos al terminar. Referencia: AWS Pricing Calculator, configurar región/horas/GB reales.

| Servicio | Supuesto para estimación | USD/mes aprox. |
|---|---|---:|
| EKS control plane | 730 h | 73 |
| EC2 worker nodes | dos t3.small, 730 h | 30–45 |
| NAT Gateway | uno + tráfico moderado | 35–50 |
| RDS PostgreSQL | db.t3.micro, 20 GB | 20–30 |
| ALB | 730 h y uso ligero | 20–30 |
| S3, CloudFront, observabilidad | consumo demo | 6–30 |
| **Total orientativo** | verificar calculadora AWS | **184–258** |

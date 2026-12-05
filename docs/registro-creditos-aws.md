# Registro de créditos AWS y control de costos

**Proyecto:** CañetePedidos · **Cuenta:** `843012954014`  
**Región:** `us-east-2` · **Última observación informada:** 5 de diciembre de 2026

## Saldo y control

| Dato | Valor |
|---|---:|
| Créditos/saldo restante observado en consola | **138 USD** |
| Días restantes informados | **182 días** |
| Cuenta AWS | `843012954014` |
| Región del laboratorio | `us-east-2` |

Los valores de saldo y días restantes corresponden a la observación compartida para este registro. Actualizar esta tabla con nuevas observaciones de la consola; el saldo puede variar por consumo, ajustes y reglas del programa de créditos.

## Bitácora de despliegue y destrucción

| Fecha | Evento | Inicio | Fin | Recursos/actividad | Resultado y observaciones |
|---|---|---:|---:|---|---|
| 2026-12-05 | Observación de créditos | 138 USD | 138 USD | Consulta de consola AWS; cuenta `843012954014`, región `us-east-2` | 182 días restantes. No representa una medición posterior a un despliegue. |
| Pendiente | Inicio de despliegue | Completar | — | Terraform: VPC, NAT Gateway, EKS, RDS, ECR, S3 y CloudFront | Anotar hora, saldo y recursos efectivamente creados. |
| Pendiente | Pruebas y operación | Completar | Completar | Microservicios, ALB, CloudFront, k6 | Anotar duración encendida, resultados de k6 y saldo observado. |
| Pendiente | Destrucción limpia | Completar | Completar | `terraform destroy` y limpieza de objetos/imágenes si hiciera falta | Confirmar recursos facturables eliminados, saldo y días restantes. |

Completar los campos pendientes únicamente con datos observados. No estimar saldo final ni horas de uso como si fueran mediciones reales.

## Inventario de costos a vigilar

La configuración Terraform del proyecto contempla recursos con cargos por tiempo encendido, solicitudes, almacenamiento o transferencia. Revisar los costos reales en AWS Billing/Cost Explorer para la cuenta y periodo de la práctica.

| Recurso | Configuración relevante | Acción de control |
|---|---|---|
| Amazon EKS | Clúster `canete-prod`; nodos administrados con dos deseados (mínimo dos, máximo cuatro). | Ejecutar `terraform destroy` cuando termine la práctica. |
| NAT Gateway | Un gateway compartido por las subredes privadas. | Evitar dejarlo activo durante periodos sin uso; verificar su eliminación tras destroy. |
| Application Load Balancer | Creado por AWS Load Balancer Controller a partir del Ingress. | Eliminar el Ingress y revisar el ALB después de retirar el controlador. |
| Amazon RDS | PostgreSQL 16, `db.t3.micro`, 20 GB gp3; sin Multi-AZ. | Exportar datos necesarios antes de destruir; no hay snapshot final automático configurado. |
| Amazon CloudFront y S3 | Distribución habilitada; bucket frontend privado. | Eliminar objetos del bucket si impiden destroy; revisar distribución y solicitudes. |
| Amazon ECR | Tres repositorios con imágenes de servicios. | Borrar imágenes si impiden eliminar repositorios durante destroy. |
| CloudWatch, Secrets Manager y otros | Logs, alertas, secretos y roles asociados según Terraform. | Revisar recursos residuales y retención después de la práctica. |

La configuración usa un solo NAT Gateway como decisión de contención de costos, pero esto no elimina los cargos por hora o por transferencia. Los importes dependen de uso real, región, tarifas vigentes, impuestos y créditos aplicables; no se presentan aquí como cotización.

## Procedimiento de cierre

1. Registrar horas de inicio y fin y guardar las evidencias que deban conservarse.
2. Exportar cualquier dato necesario de PostgreSQL antes de destruir RDS.
3. Retirar los manifiestos de aplicación y los componentes instalados fuera de Terraform, incluidos los charts Helm, y evitar dejar Ingress activos que mantengan un ALB.
4. Desde `infra/`, con el backend y estado correctos, revisar y ejecutar `terraform destroy`.
5. Si Terraform no puede borrar S3 o ECR por tener contenido, vaciar el bucket del frontend y borrar las imágenes correspondientes; repetir la destrucción. Conservar el bucket de estado hasta validar que la infraestructura fue eliminada y respaldar el estado si se requiere.
6. Verificar en consola que no queden EKS, instancias/nodos, NAT Gateways, ALB, RDS, distribuciones CloudFront u otros recursos del laboratorio. Anotar saldo y días restantes posteriores.

## Formato para próximas anotaciones

| Fecha y hora (America/Lima) | Evento | Saldo observado | Días restantes | Horas encendido desde última anotación | Recursos y notas |
|---|---|---:|---:|---:|---|
|  |  |  |  |  |  |

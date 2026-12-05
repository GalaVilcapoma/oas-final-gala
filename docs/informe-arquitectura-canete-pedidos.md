# Informe técnico de arquitectura — CañetePedidos

**Proyecto:** CañetePedidos · **Repositorio:** `GalaVilcapoma/oas-final-gala`  
**Región AWS:** `us-east-2` · **Cuenta:** `843012954014`  
**Fecha de elaboración:** 5 de diciembre de 2026

## Resumen ejecutivo

CañetePedidos es una aplicación académica de pedidos con un frontend web estático y tres APIs Flask independientes: `usuarios`, `pedidos` y `pagos`. Los servicios se empaquetan como contenedores y se despliegan en Amazon EKS. El tráfico web se sirve mediante CloudFront desde un bucket S3 privado; las solicitudes `/api/*` se dirigen al Application Load Balancer (ALB), que publica los servicios Kubernetes mediante Ingress. Los datos se almacenan en Amazon RDS for PostgreSQL dentro de subredes privadas.

La infraestructura se define en Terraform. Este informe describe la arquitectura declarada en el repositorio; no certifica por sí solo que todos los recursos estén desplegados actualmente. El diagrama fuente editable está en [`arquitectura-canete-pedidos.mmd`](arquitectura-canete-pedidos.mmd).

## Arquitectura

La VPC usa el bloque `10.20.0.0/16` y dos zonas de disponibilidad. Contiene dos subredes públicas (`10.20.0.0/24` y `10.20.1.0/24`) y dos privadas (`10.20.10.0/24` y `10.20.11.0/24`). Terraform configura un NAT Gateway compartido para la salida de los recursos privados. El ALB internet-facing se crea en las subredes públicas; los nodos administrados de EKS y RDS usan las privadas.

El clúster se llama `canete-prod` y tiene acceso público y privado al endpoint de Kubernetes. Su grupo administrado `canete-workers` está configurado con dos nodos deseados, mínimo dos y máximo cuatro; el tipo de instancia se define mediante Terraform. La base RDS es PostgreSQL 16, clase `db.t3.micro`, almacenamiento gp3 de 20 GB, cifrado habilitado, acceso privado y sin Multi-AZ.

El diagrama editable completo, con subredes, controladores, servicios y relaciones de aplicación, se encuentra en [`arquitectura-canete-pedidos.mmd`](arquitectura-canete-pedidos.mmd). Se mantiene como archivo independiente para que pueda renderizarse en Mermaid y no dependa de un filtro específico al exportar este informe a PDF.

### Componentes y flujo

| Componente | Responsabilidad y configuración declarada |
|---|---|
| CloudFront + S3 | Distribución del frontend; bucket privado, acceso mediante Origin Access Control. |
| CloudFront + ALB | El comportamiento `/api/*` reenvía las solicitudes al origen API configurado (`api_origin_domain`). |
| AWS Load Balancer Controller | Controlador instalado en el clúster, con rol IAM asociado mediante IRSA; crea y reconcilia el ALB para el Ingress. |
| `usuarios` | API Flask para registrar y consultar clientes; Deployment inicial de dos réplicas. |
| `pedidos` | Coordina el pedido: valida al cliente a través de `usuarios` y solicita la autorización simulada a `pagos`. Deployment inicial de dos réplicas. |
| `pagos` | API Flask para registrar y consultar pagos simulados; no procesa cargos ni tarjetas reales. Deployment inicial de dos réplicas. |
| HPA de `pedidos` | Escala el Deployment entre dos y seis réplicas según CPU, con objetivo de utilización de 60%. |
| RDS PostgreSQL | Base administrada privada; los manifiestos asignan esquemas separados para cada servicio. |
| ECR | Repositorios `canete-usuarios`, `canete-pedidos` y `canete-pagos`; escaneo al publicar y etiquetas inmutables según Terraform. |
| k6 | Script de carga de `load-test/k6-load-test.js`; consulta el endpoint de pedidos. |

## Despliegue y operación en Kubernetes

1. Crear en `us-east-2` el bucket remoto de estado Terraform con versionado y cifrado. Completar `infra/terraform.tfvars` a partir del ejemplo, incluyendo un nombre globalmente único para el bucket del frontend, configuración de repositorio y valores requeridos. No guardar secretos en Git.
2. Desde `infra/`, inicializar Terraform con el backend S3, revisar el plan y aplicar la infraestructura. La configuración crea la VPC, EKS, RDS, secretos, ECR, CloudFront, S3 y roles IAM asociados.
3. Instalar External Secrets Operator y AWS Load Balancer Controller, configurar el `ClusterSecretStore` `aws-secretsmanager` y completar `k8s/01-config-secrets.yaml` con los valores de los recursos creados. El controlador necesita el rol `alb_controller_role_arn`; las aplicaciones usan el rol IRSA `app_secrets_role_arn` para leer el secreto de base de datos.
4. Publicar las imágenes en ECR y aplicar los manifiestos del directorio `k8s/`. Los Deployments tienen solicitudes y límites de CPU/memoria y probes HTTP `/health`; los Services son `ClusterIP`. El Ingress enruta `/api/usuarios`, `/api/pedidos` y `/api/pagos` al servicio correspondiente.
5. Esperar a que el Ingress aprovisione el ALB. Configurar `api_origin_domain` con el DNS de ese ALB y volver a aplicar Terraform para asociarlo como origen API de CloudFront. Publicar los archivos estáticos con `aws s3 sync frontend/ s3://TU_BUCKET_FRONTEND/`.
6. Comprobar pods, endpoints, Ingress, estado del HPA y respuestas HTTP. El flujo de CI/CD documentado usa GitHub Actions con OIDC para publicar imágenes y actualizar Deployments; requiere configurar los valores y permisos del repositorio.

## Pruebas de carga con k6

El script actual (`load-test/k6-load-test.js`) realiza `GET /api/pedidos` y valida que cada respuesta tenga estado HTTP 200. Si no se define `BASE_URL`, usa `http://localhost:8080`; para probar el despliegue se debe indicar el endpoint accesible, por ejemplo la URL de CloudFront, según la configuración de rutas.

| Parámetro | Configuración del script |
|---|---|
| Duración | 3 minutos |
| Usuarios virtuales | 10 VUs constantes |
| Endpoint | `GET ${BASE_URL}/api/pedidos` |
| Umbral de errores HTTP | `http_req_failed` < 5% (`rate<0.05`) |
| Umbral de latencia | `http_req_duration` p95 < 1,500 ms |
| Comprobación funcional | La respuesta de pedidos tiene estado 200 |

**Resultados observados:** el repositorio no incluye una salida de k6 ni un artefacto con métricas de una corrida. Por tanto, no se atribuyen valores medidos de tasa de error o latencia. Después de ejecutar la prueba contra el despliegue, registrar aquí fecha, `BASE_URL`, versión de imágenes, estado de cada umbral, solicitudes totales, tasa de error y p95. Los umbrales anteriores son criterios configurados, no resultados.

Ejemplo de ejecución desde la raíz del repositorio:

```sh
k6 run -e BASE_URL=https://DOMINIO_CLOUDFRONT load-test/k6-load-test.js
```

## Video demostrativo

[Ver la grabación del despliegue en vivo en AWS EKS (us-east-2)](https://drive.google.com/drive/folders/1S4VAbM4MsSqHb1imAB61IMFOQzizhG45)

El video documenta el aprovisionamiento con Terraform, los microservicios en Kubernetes EKS, la exposición mediante ALB y CloudFront, las pruebas de carga con k6 y la destrucción limpia de recursos.

## Limpieza de recursos

La infraestructura genera costos mientras permanece activa. Antes de destruirla, conservar las evidencias requeridas y exportar cualquier dato que se necesite: RDS tiene `skip_final_snapshot = true`, por lo que Terraform no crea snapshot final.

1. Retirar los manifiestos de aplicación y los componentes instalados fuera de Terraform (por ejemplo, charts Helm de External Secrets Operator y AWS Load Balancer Controller) según el procedimiento del despliegue; evitar dejar Ingress que mantengan un ALB activo.
2. Desde `infra/`, usar el mismo backend/estado del despliegue, revisar el plan de destrucción y ejecutar:

   ```sh
   terraform destroy
   ```

3. Si la destrucción se detiene porque el bucket S3 contiene objetos o ECR tiene imágenes, vaciar el bucket del frontend y eliminar las imágenes que bloqueen la eliminación; después volver a ejecutar `terraform destroy`. No borrar el bucket que contiene el estado Terraform hasta confirmar que la destrucción terminó y que el estado ya no se necesita.
4. Comprobar en AWS que no queden recursos del laboratorio facturables, en particular NAT Gateway, ALB, EKS, RDS, CloudFront y volúmenes/recursos auxiliares. Conservar el bucket de estado solo si se requiere para auditoría; de lo contrario, eliminarlo manualmente después de validar y respaldar el estado.
5. Registrar en el control de costos la fecha y hora de inicio y fin, recursos eliminados, saldo observado y días restantes.

## Exportación a PDF

El Markdown está estructurado para exportación. Con Pandoc instalado, desde la raíz del repositorio:

```sh
pandoc docs/informe-arquitectura-canete-pedidos.md -o docs/informe-arquitectura-canete-pedidos.pdf --toc
```

El diagrama Mermaid se conserva como fuente editable y puede exportarse por separado desde un renderizador Mermaid compatible.

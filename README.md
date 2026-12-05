# CañetePedidos — OAS S13 AP10

Solución académica con tres APIs Flask, frontend estático, Docker Compose, Terraform, EKS, CI/CD OIDC y documentación.

## Despliegue principal en AWS

La región de trabajo de la práctica es **`us-east-2`** en la cuenta AWS `843012954014`, que reportaba un saldo inicial verificado de **118.00 USD** y **183 días restantes** del plan gratuito antes del despliegue. Aunque el enunciado menciona `us-east-1` como región predeterminada, se utiliza aquí `us-east-2` por ser la región configurada en la cuenta.

### 1. Preparar variables y OIDC

Crea un bucket de estado Terraform en `us-east-2` con versionado y cifrado. En `infra/`, copia `terraform.tfvars.example` a `terraform.tfvars` y completa el nombre globalmente único del bucket frontend, organización y repositorio de GitHub y demás valores. El archivo `terraform.tfvars` está excluido de Git. Verifica que la identidad AWS usada por Terraform tenga permisos para crear los recursos.

Terraform configura el proveedor OIDC de GitHub y el rol de despliegue restringido al repositorio/branch configurados. Después del primer `terraform apply`, registra en GitHub el secret `AWS_ROLE_ARN` usando el output `github_actions_role_arn` y la variable `EKS_CLUSTER` con el nombre del clúster. El workflow usa OIDC y la región `us-east-2`; no requiere claves IAM estáticas.

### 2. Aplicar Terraform

Desde `infra/`, configura el backend S3 en la misma región y crea la infraestructura:

```sh
terraform init -backend-config="bucket=TU_BUCKET_ESTADO" -backend-config="key=canetepedidos/terraform.tfstate" -backend-config="region=us-east-2"
terraform plan
terraform apply
```

### 3. Desplegar en EKS

Instala External Secrets Operator y AWS Load Balancer Controller usando el output `alb_controller_role_arn`. Configura el `ClusterSecretStore` llamado `aws-secretsmanager`. Ajusta en `k8s/01-config-secrets.yaml` los outputs de Secrets Manager, RDS y el rol IRSA `app_secrets_role_arn`; las imágenes de los manifiestos apuntan a ECR en `us-east-2`. Despliega con:

```sh
kubectl apply -f k8s/
```

El Ingress genera el ALB. Actualiza `api_origin_domain` en `terraform.tfvars` con su DNS y ejecuta `terraform apply` otra vez para que CloudFront dirija `/api/*` a ese ALB. Publica el frontend con `aws s3 sync frontend/ s3://TU_BUCKET_FRONTEND/`. El workflow de GitHub construye y publica las imágenes en ECR y actualiza los Deployments existentes en cada push a `main`.

### 4. Evidencias, video y limpieza

Verifica el estado del despliegue, registra los créditos y evidencias en `docs/`, y graba el video de 6–8 minutos. Al finalizar la práctica, ejecuta desde `infra/`:

```sh
terraform destroy
```

Vacía el bucket del frontend y borra imágenes ECR si bloquean la destrucción. Desinstala recursos Helm externos y conserva el bucket del estado hasta confirmar la limpieza. RDS está configurado sin snapshot final; exporta cualquier dato que necesites antes de destruir.

## Prueba local opcional

La prueba local con Docker Compose es opcional y no es requisito previo para iniciar el despliegue AWS. Si deseas usarla, requiere Docker Compose v2 y una variable de entorno `DB_PASSWORD` (no se guarda en el repositorio):

```powershell
$env:DB_PASSWORD = Read-Host "Contraseña local para PostgreSQL"
docker compose up --build
```

Abre http://localhost:8080. Registra un cliente y crea un pedido; pedidos valida al cliente por REST y solicita el pago simulado a pagos. Para cerrar y borrar datos locales:

```sh
docker compose down -v
```

## Video Demostrativo

[Grabación del despliegue en vivo en AWS EKS (us-east-2)](https://drive.google.com/drive/folders/1S4VAbM4MsSqHb1imAB61IMFOQzizhG45)

El video muestra el aprovisionamiento con Terraform, los microservicios desplegados en Kubernetes EKS, la exposición mediante ALB y CloudFront, las pruebas de carga con k6 y la destrucción limpia de los recursos.

## Primer commit

```sh
git init -b main
git add .
git commit -m "feat: implementa plataforma CañetePedidos AP10"
git branch -M main
git push -u origin main
```

Más detalle: `docs/caso.md`, `docs/costos.md` y `docs/informe.md`.

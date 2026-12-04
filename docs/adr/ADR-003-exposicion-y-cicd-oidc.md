# ADR-003: Exposición y CI/CD OIDC

**Estado:** Aceptado

## Contexto
La web estática necesita CDN, las APIs una entrada HTTP y el pipeline debe acceder a AWS sin claves persistentes.

La infraestructura y el pipeline de la práctica utilizan AWS `us-east-2` como región de trabajo.

## Opciones evaluadas
ALB público para todo; CloudFront con S3 privado y ALB API; claves IAM de larga duración o federación OIDC.

## Decisión
S3 privado con OAC detrás de CloudFront, rutas `/api/*` hacia ALB, e IAM OIDC para GitHub Actions con rol acotado a ECR/EKS.

## Consecuencias
Se reduce la exposición del origen estático y se evitan claves almacenadas en GitHub. Se requiere ajustar origen/DNS y revisar permisos trust policy por repositorio.

## Costo
CloudFront/S3 y ALB facturan uso; federación OIDC no tiene costo de credenciales, pero requiere configuración IAM inicial.
## Entorno de referencia
Despliegue de la práctica en AWS us-east-2, cuenta 843012954014, con saldo inicial verificado de 118.00 USD y 183 días restantes del plan gratuito antes de iniciar.

# AWS Amplify

> Ancla mental: un push a Git y tu web viva en AWS

![Mapa mental de AWS Amplify](../mapas/aws-amplify.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-amplify.html){ .md-button }

## Propiedades

### Qué es

- Compila, publica y escala apps web en AWS
- Detecta tu framework y monta el build
- Hosting, base de datos y sign-in en una cuenta

### Frontend

- 18 frameworks: React, Next.js, Nuxt, Astro
- Soporta SSR, streaming e imágenes optimizadas

### Backend

- PostgreSQL gestionado por Amplify
- Sign-in con Better Auth gestionado
- Data API HTTPS compatible con PostgREST

### Entornos

- preview y production desde el inicio
- Entornos con URL, secrets e IAM propios
- Cada entorno guarda su data en ramas propias

### CI/CD

- Publica con cada push a GitHub o GitLab
- También desde tu equipo con la CLI
- Deployments inmutables con URL única
- Vista previa de cada cambio antes de publicar

## Ventajas

### Velocidad

- De código a URL viva en menos de un minuto
- Redespliegue en segundos tras cada cambio
- Rollback de un paso si algo se rompe

### Sin fricción

- Sin CloudFormation, CDK ni JSON de IAM
- IAM y credenciales gestionados por Amplify
- Integraciones vía variables de entorno

### Escala

- Crece en la infraestructura AWS sin migrar
- Conecta S3, Aurora DSQL o Bedrock

### Equipo

- Invita al equipo sin coste extra
- Tope de gasto configurable

## Desventajas

### Repositorios

- Solo GitHub y GitLab: ni Bitbucket
- Sin repo: solo despliegue local con CLI

### Backend

- Un solo backend por app, sin más
- El push a Git no crea el backend
- Borrar la app borra también el backend

### Control

- La infra se genera desde tu código
- Menos control fino que un IaC explícito

### Precio

- Precio por plan, no el pago por uso clásico
- El plan cubre hosting, backend y equipo

## Fuentes

AWS Amplify User Guide (Getting started, conceptos clave y backends) y página de producto AWS Amplify (consultadas el 29-dic-2026).

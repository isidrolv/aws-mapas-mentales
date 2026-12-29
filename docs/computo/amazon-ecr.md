# Amazon ECR

> Ancla mental: el registro privado de imágenes de AWS

![Mapa mental de Amazon ECR](../mapas/amazon-ecr.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-ecr.html){ .md-button }

## Propiedades

### Qué es

- Registro de imágenes gestionado por AWS
- Privado, con permisos IAM por recurso
- Docker, imágenes OCI y artefactos OCI

### Funciones

- Ciclo de vida limpia lo no usado
- Escaneo de vulnerabilidades al push
- Réplica entre regiones y cuentas
- Pull-through cache de registros externos

### Firma

- Firma automática al subir imágenes
- Tags inmutables si los activas

### Integración

- Extensión natural de ECS y EKS
- Push y pull con tu CLI de siempre

### Precio

- Pagas almacenamiento y transferencia
- Firma y réplica: opt-in facturables

## Ventajas

### Seguridad

- Permisos finos con políticas IAM
- Acceso sin claves fijas vía IAM
- Escanea antes de desplegar nada

### Operación

- Alta disponibilidad y escalado (HA)
- Limpieza automática programable
- Caché de imágenes externas cerca

### Ecosistema

- Nativo para ECS, EKS y Batch
- Publica imágenes abiertas en ECR Public

## Desventajas

### Coste

- Los pulls repetidos suman transferencia
- Réplica duplica el almacenamiento

### Gobernanza

- Tags mutables salvo que los cierres
- El registro público es otro servicio

### Regional

- Cada imagen vive en su región por defecto
- Copiar entre regiones hay que activarlo

## Fuentes

Amazon ECR User Guide (What is Amazon ECR y features) y página de precios de Amazon ECR (consultadas el 28-dic-2026).

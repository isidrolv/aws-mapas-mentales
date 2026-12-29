# Amazon Inspector

> Ancla mental: busca vulnerabilidades y exposición de red, sin parar

![Mapa mental de Amazon Inspector](../mapas/amazon-inspector.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-inspector.html){ .md-button }

## Propiedades

### Escaneo continuo

- Descubre y escanea cargas automáticamente
- Reescanea tras cambios o nuevas CVE
- EC2, imágenes ECR y funciones Lambda

### También evalúa

- Exposición de red no deseada
- AMI y benchmarks CIS de SO
- Repositorios: SAST, SCA e IaC

### Hallazgos

- Finding con detalle y remediación
- Se cierra solo si lo corriges
- Supresión con reglas y filtros

### Priorización

- Risk score ajustado a tu entorno
- Menor si no hay ruta a internet
- Panel con los hallazgos de mayor impacto

## Ventajas

### Sin mantenimiento

- Sin programar escaneos manuales
- Impacto mínimo en tu flota
- Prueba gratis de 15 días

### Multicloud y organización

- También Azure y GCP
- Administración con AWS Organizations
- Integración con Security Hub y EventBridge

### Coste claro

- Pago por uso, sin mínimos
- Estimación de gasto en consola

## Desventajas

### Costes por recurso

- EC2: $1,2528 por instancia/mes con agente
- Agentless: $1,75 por instancia/mes
- Imagen ECR: $0,09 inicial + $0,01 reescaneo

### Alcance

- Gestiona vulnerabilidades, no ataques activos
- Agentless crea snapshots EBS de pago
- CIS y AMI on-demand fuera de la prueba

### Facturación

- Reescaneos frecuentes suman coste
- Repositorios &gt;10 MB cuentan como varios
- Lambda: estándar $0,30 y código $0,60

## Fuentes

Amazon Inspector User Guide (qué es, características) y página oficial de precios de Amazon Inspector, consultados el 28-dic-2026.

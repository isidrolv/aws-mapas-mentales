# Amazon ECS

> Ancla mental: contenedores Docker con orquestación AWS

![Mapa mental de Amazon ECS](../mapas/amazon-ecs.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-ecs.html){ .md-button }

## Propiedades

### Qué es

- Orquestador de contenedores gestionado
- Despliegue, escala y administración de apps
- Integrado con ECR y con Docker

### Piezas

- Task definition: el plano de la app
- Task: trabajo que corre y se detiene
- Service: app larga duración sin estado
- Cluster: la infra que lo soporta

### Capacidad

- Fargate serverless o tus instancias EC2
- Managed Instances: AWS opera la flota
- Anywhere: servidores propios al cluster

### Escalado

- Auto Scaling de servicios (tareas)
- Auto Scaling de clúster (instancias)

### Coste

- Orquestación sin coste adicional
- Pagas el cómputo subyacente elegido

## Ventajas

### Menos fricción

- Buenas prácticas de AWS ya integradas
- Sin operar un plano de control propio
- Te centras en la app, no en el entorno

### Flexibilidad

- Linux y Windows; x86 y ARM (Graviton)
- Corre en nube, on-prem o el edge
- Fargate para no tocar servidores

### Integración

- Con ECR, CloudWatch y ELB de serie
- Balanceadores y monitoreo integrados
- Local Zones, Wavelength y Outposts

## Desventajas

### Cerrado a AWS

- No es Kubernetes: estándar propio AWS
- Menos portable que K8s entre nubes

### Operación

- Modo EC2: tú gestionas la capacidad
- En EC2 mantienes las instancias subyacentes

### Costes adicionales

- Anywhere cobra por instancia y hora
- Managed Instances suma tarifa extra

## Fuentes

Amazon ECS Developer Guide (What is Amazon ECS y zonas soportadas) y página de precios de Amazon ECS (consultadas el 28-dic-2026).

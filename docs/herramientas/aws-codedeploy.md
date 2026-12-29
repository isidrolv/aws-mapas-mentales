# AWS CodeDeploy

> Ancla mental: despliegue automatizado sin cortar el servicio

![Mapa mental de AWS CodeDeploy](../mapas/aws-codedeploy.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-codedeploy.html){ .md-button }

## Propiedades

### Plataformas

- Despliega a EC2, on-prem, Lambda y ECS
- Contenido casi ilimitado: código, paquetes...
- Desde S3, GitHub o Bitbucket

### Despliegues EC2

- In-place: para y actualiza cada instancia
- Blue/green: ambiente nuevo y redirige tráfico

### Serverless y contenedores

- Lambda: canary, lineal o todo de golpe
- ECS: blue/green con task sets de reemplazo

### Piezas

- AppSpec define cómo desplegar cada revisión
- Deployment group: a qué instancias llegar
- El agente de CodeDeploy corre en cada nodo

## Ventajas

### Sin cortes

- Maximiza disponibilidad durante el pase
- Puedes probar el ambiente nuevo antes de rutear

### Control

- Para y haz rollback si algo falla
- Reporte de qué revisión fue a qué instancia
- Despliegues concurrentes de varias apps

### Escala

- De una instancia a miles
- Platform-agnostic: reutiliza tu setup

### Sin cambiar código

- No hay que tocar tu código existente
- Adopta fácil en cualquier toolchain

## Desventajas

### Límites

- Blue/green en EC2 solo con instancias AWS
- Lambda y ECS no usan in-place

### Preparación

- Exige agente instalado en cada instancia
- AppSpec y grupos bien configurados

### Complejidad

- Copiar un ASG o elegir instancias manualmente
- Ventanas de espera y reruteo: hay que afinar

## Fuentes

AWS CodeDeploy User Guide (qué es, plataformas de cómputo y tipos de despliegue), consultada el 29-dic-2026.

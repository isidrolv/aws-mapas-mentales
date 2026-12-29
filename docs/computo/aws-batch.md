# AWS Batch

> Ancla mental: lotes en cola, sin servidores que tocar

![Mapa mental de AWS Batch](../mapas/aws-batch.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-batch.html){ .md-button }

## Propiedades

### Qué es

- Servicio gestionado de cómputo por lotes
- Planifica, programa y ejecuta trabajos
- Cargas de ML, simulación y analítica

### Piezas

- Cola de trabajos con prioridades
- Definición de trabajo: plano del contenedor
- Fargate, EC2 o ECS Managed Instances
- Planificación FIFO o fair-share

### Trabajos array

- Un array lanza hasta 10.000 hijos
- Hermanos con misma definición y vCPUs
- Dependencias SEQUENTIAL o N\_TO\_N

### Coste

- Sin coste extra: pagas los recursos
- Vale con Spot, Savings Plans y RI

## Ventajas

### Sin infraestructura

- Sin instalar software de gestión de lotes
- Cientos de miles de trabajos sin servidores
- Escala el cómputo según los trabajos

### Optimización

- Reparte trabajos para bajar el coste
- Colas de prioridad: lo urgente primero
- Lanza y libera cómputo según demanda

### Integración

- Sobre ECS, EKS, Fargate, EC2, SageMaker
- Encola entrenamientos de SageMaker
- Redes, roles IAM y VPC de AWS de serie

## Desventajas

### Curva de aprendizaje

- Definiciones, colas y entornos que montar
- Exige manejar contenedores, VPC e IAM
- Prioridades y shares se ajustan a mano

### Límites de uso

- Todo trabajo corre como contenedor
- Pensado para lotes, no para servicios web
- Entornos no gestionados: nodos a tu cargo

### Coste oculto

- Mínimos de vCPU se pagan sin trabajos
- Umbral de Spot bajo: lotes en espera

## Fuentes

AWS Batch User Guide (What is AWS Batch, components y array jobs) y páginas oficiales de AWS Batch y sus precios (consultadas el 28-dic-2026).

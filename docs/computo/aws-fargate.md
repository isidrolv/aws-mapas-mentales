# AWS Fargate

> Ancla mental: contenedores sin servidores que tocar

![Mapa mental de AWS Fargate](../mapas/aws-fargate.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-fargate.html){ .md-button }

## Propiedades

### Qué es

- Cómputo serverless para ECS y EKS
- Especifias vCPU y memoria por tarea o pod
- Cada tarea tiene kernel y red propios

### Tamaños

- Desde 0,25 hasta 32 vCPU por tarea
- Memoria de 0,5 GB hasta 244 GB
- 20 GB de almacenamiento efímero incluidos

### Precio

- Por segundo, mínimo 1 min (5 min en Windows)
- Se cobra vCPU, memoria y almacenamiento extra
- Windows y ARM solo en ECS, no en EKS

### Modos

- Fargate Spot: hasta 70 % de descuento
- En ECS, Spot avisa 2 min antes de cortar
- EKS no soporta Fargate Spot

### Plataformas

- Linux 2, Bottlerocket y Windows Server
- Cada tarea arranca con la versión más nueva

## Ventajas

### Sin infra

- Sin servidores que provisionar ni escalar
- Sin SO que parchear ni daemons que cuidar

### Aislamiento

- Cada pod corre en su propia máquina virtual
- No se comparten CPU, memoria ni red

### Escala

- Capacidad al instante, sin planificar
- El coste sigue el uso real de cada tarea

### Ahorro

- Savings Plans: hasta 50 % sobre Fargate
- Spot para cargas que toleran interrupciones

## Desventajas

### Coste

- Windows es más caro y factura 5 min mínimo
- El almacenamiento que exceda 20 GB se paga

### Restricciones

- Sin GPUs ni chips Inferentia
- En EKS: sin daemonsets ni pods privilegiados
- En EKS: sin volúmenes EBS (EFS sí)

### Operación

- No hay nodo: ni SSH ni AMIs propias
- Un pod sin profile Fargate queda colgado

### Disponibilidad

- EKS: solo subredes privadas, con NAT
- No existe en Outposts ni Local Zones

## Fuentes

AWS Fargate para Amazon ECS (arquitectura), AWS Fargate para Amazon EKS y página de precios de AWS Fargate (consultadas el 28-dic-2026).

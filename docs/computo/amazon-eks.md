# Amazon EKS

> Ancla mental: Kubernetes sin operar el plano de control

![Mapa mental de Amazon EKS](../mapas/amazon-eks.png)

[Abrir el mapa interactivo (HTML)](../mapas/amazon-eks.html){ .md-button }

## Propiedades

### Qué es

- Kubernetes gestionado por AWS
- AWS opera y escala el plano de control
- Certificado conforme a Kubernetes

### Modos

- Estándar: tú cuidas los nodos EC2
- Auto Mode: AWS también gestiona nodos
- Anywhere e híbrido: tu datacenter

### Precio

- 0,10 USD/h por clúster (estándar)
- Soporte extendido: 0,60 USD/hora
- Nodos, EBS e IPv4 se pagan aparte

### Versiones

- Cada versión: 14 meses de soporte
- 12 meses más en soporte extendido

### Acceso

- IAM junto al RBAC de Kubernetes
- Herramientas K8s de la comunidad valen

## Ventajas

### Menos operación

- Sin operar etcd ni el API server
- Auto Mode parchea y escala nodos
- Despliegues más rápidos, menos carga

### Ecosistema

- Apps K8s corren sin refactorizar
- Argo CD y ACK como capacidades
- Plugins y herramientas comunitarias

### Flexibilidad

- Todo el catálogo EC2, Graviton incluido
- Fargate para pods sin servidores
- Clústeres locales en Outposts también

## Desventajas

### Coste base

- Cobra por clúster aunque esté vacío
- Un clúster por entorno multiplica coste
- No actualizar: de 0,10 a 0,60 USD/h

### Operación

- Kubernetes sigue siendo complejo
- En estándar, parchear nodos es tuyo
- El tráfico plano-nodos se tarifica

### Ciclo de versiones

- Actualiza cada ~14 meses o paga
- El extendido solo dura 12 meses

## Fuentes

Amazon EKS User Guide (What is Amazon EKS) y página de precios de Amazon EKS (consultadas el 28-dic-2026).

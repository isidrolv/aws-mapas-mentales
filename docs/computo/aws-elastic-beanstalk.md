# AWS Elastic Beanstalk

> Ancla mental: tú subes el código, AWS monta el entorno

![Mapa mental de AWS Elastic Beanstalk](../mapas/aws-elastic-beanstalk.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-elastic-beanstalk.html){ .md-button }

## Propiedades

### Qué es

- PaaS: despliegue web sin gestionar infra
- Provisiona EC2 o EKS, balanceo y escalado
- Vigila la salud del entorno por ti

### Plataformas

- Go, Java, .NET, Node.js, PHP, Python, Ruby
- Contenedores Docker con tu propio stack
- Cluster: sin plataforma; tú traes imagen

### Dos modos

- Standard: apps sobre instancias EC2
- Cluster: varias apps en un EKS común
- Cluster: despliegues y escalado más rápidos

### Entornos

- Entorno web y entorno worker
- Consola, EB CLI, GitHub Action, IaC

### Coste

- Sin cargo propio: pagas los recursos
- Standard rentable con pocas apps

## Ventajas

### Productividad

- Subes el código y el entorno se monta
- Balanceo, escalado y salud gestionados
- Métricas y eventos en la propia consola

### Control

- Los recursos viven en tu cuenta AWS
- La flota escala sola con la demanda

### Casos ideales

- Webs y APIs para equipos sin DevOps
- Prototipos y MVP en minutos
- Activo: nuevas regiones desde dic-2025

## Desventajas

### Plataformas caducan

- Las ramas de plataforma se retiran
- Rama retirada: sin parches ni soporte
- 90 días de gracia tras la retirada

### Restricciones

- Windows solo en modo Standard
- En Cluster tu app va en contenedor

### Coste a escala

- Cada entorno Standard repite su pila
- Cluster suma el EKS: 0,10 USD/hora
- Muchas apps grandes: mejor otra vía

## Fuentes

AWS Elastic Beanstalk Developer Guide (What is AWS Elastic Beanstalk y platform support policy) y página oficial del servicio (consultadas el 28-dic-2026).

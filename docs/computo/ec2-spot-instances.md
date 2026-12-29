# EC2 Spot Instances

> Capacidad sobrante de AWS a precio reducido

![Mapa mental de EC2 Spot Instances](../mapas/ec2-spot-instances.png)

[Abrir el mapa interactivo (HTML)](../mapas/ec2-spot-instances.html){ .md-button }

## Propiedades

### Precio

- Hasta 90 % por debajo del precio On-Demand
- Lo fija AWS por tipo de instancia y zona, con cambios graduales
- Historial de precios de los últimos 3 meses
- Precio máximo opcional: si lo fijas, hay más interrupciones

### Capacidad

- Usa capacidad EC2 que no se está utilizando
- Pool: mismo tipo de instancia y misma zona de disponibilidad
- Se lanza cuando hay capacidad disponible

### Solicitudes

- Única: no se vuelve a pedir tras una interrupción
- Persistente: AWS la reenvía tras cada interrupción

### Interrupciones

- Por defecto se termina; también puede detenerse o hibernar
- Aviso de 2 minutos antes (salvo en hibernación)
- Recomendación de reequilibrio: aviso anticipado de riesgo

### Gestión

- Spot Fleet y EC2 Fleet: varios tipos y zonas a la vez
- Estrategia recomendada: price-capacity-optimized
- Auto Scaling groups con Capacity Rebalancing

## Ventajas

### Ahorro

- Mucho más cómputo por el mismo presupuesto
- Pagas solo por el tiempo de uso

### Escala

- Aprovecha la escala masiva de AWS
- Procesa grandes volúmenes de datos a bajo coste

### Integración

- Compatible con ECS, EKS y Kubernetes autogestionado
- Funciona con EMR, Hadoop, Spark y SageMaker
- Se integra con Jenkins y Spinnaker para CI/CD

### Casos ideales

- Cargas sin estado y tolerantes a fallos
- Big data, machine learning y HPC
- Servidores web, CI/CD y entornos de prueba

## Desventajas

### Interrupciones

- AWS puede recuperar la instancia cuando necesita capacidad
- Aviso previo de solo 2 minutos para guardar estado
- No admiten protección contra terminación

### Disponibilidad

- Sin garantía de capacidad: el lanzamiento puede esperar
- Si el precio supera tu máximo, se interrumpe
- Varía según zona, tipo de instancia y momento

### Complejidad

- Requiere apps tolerantes a fallos y con checkpoints
- Conviene capturar los avisos con EventBridge
- Conviene diversificar tipos y zonas

### Restricciones

- No aplican Savings Plans
- No apto para cargas que no toleran interrupciones

## Fuentes

Amazon EC2 User Guide (Spot Instances, interrupciones y estrategias de asignación) y página de producto Amazon EC2 Spot.

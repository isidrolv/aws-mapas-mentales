# Compute Savings Plans

> Ancla mental: descuento por compromiso, con máxima flexibilidad

![Mapa mental de Compute Savings Plans](../mapas/compute-savings-plans.png)

[Abrir el mapa interactivo (HTML)](../mapas/compute-savings-plans.html){ .md-button }

## Propiedades

### Compromiso

- Compromiso en $/hora por 1 o 3 años
- Precio fijo durante todo el plazo
- Todo, parcial o sin pago por adelantado

### Cobertura

- Hasta 66 % de descuento sobre On-Demand
- Vale para EC2, Fargate y Lambda
- Se aplica automáticamente a tu uso

### Flexibilidad

- Sin importar familia, tamaño, SO o tenancy
- También entre regiones y zonas
- De EC2 a Fargate o Lambda sin perderlo

### Gestión

- Recomendaciones en Cost Explorer
- Informes y alertas de presupuesto
- Uso extra se cobra a tarifa On-Demand

## Ventajas

### Ahorro con libertad

- Cambia de c5 a m5 sin perder el plan
- Migra de región sin recomprar
- Ideal si tu arquitectura evoluciona

### Simplicidad

- Un solo plan para cómputo variado
- El descuento se aplica solo, sin activarlo

### Ecosistema

- Cubre EC2 en clústeres ECS, EKS y EMR
- Compatible con Windows y Linux

## Desventajas

### Compromiso fijo

- Los términos no cambian tras la compra
- Pagas el compromiso aunque no lo uses

### Cobertura limitada

- 66 % frente al 72 % de EC2 Instance SP
- No cubre el cargo de EKS, solo sus EC2
- Cuota Dedicated de $2/h sin descuento

### Alcance

- Solo EC2, Fargate y Lambda
- SageMaker y bases de datos: otros planes
- Instancias u-metal no cubiertas

## Fuentes

AWS Savings Plans User Guide (qué son, tipos de planes) y página oficial Compute and EC2 Instance Savings Plans Pricing, consultados el 28-dic-2026.

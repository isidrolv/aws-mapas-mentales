# EC2 Instance Savings Plans

> Ancla mental: máximo descuento a cambio de familia y región fijas

![Mapa mental de EC2 Instance Savings Plans](../mapas/ec2-instance-savings-plans.png)

[Abrir el mapa interactivo (HTML)](../mapas/ec2-instance-savings-plans.html){ .md-button }

## Propiedades

### Compromiso

- Compromiso en $/hora por 1 o 3 años
- Familia de instancias concreta en una región
- Ejemplo: m5 en Virginia del Norte

### Cobertura

- Hasta 72 % de descuento sobre On-Demand
- Se aplica automáticamente a esa familia
- Uso extra se cobra a tarifa On-Demand

### Flexibilidad

- Cualquier tamaño dentro de la familia
- Cambia de SO o de tenancy
- Entre zonas de disponibilidad de la región

### Gestión

- Recomendaciones en Cost Explorer
- Todo, parcial o sin pago inicial
- Precio fijo durante todo el plazo

## Ventajas

### Máximo ahorro

- El mayor descuento de los planes de cómputo
- Ideal para familias de instancias estables

### Sin rigidez diaria

- De c5.xlarge a c5.2xlarge libremente
- De Windows a Linux sin perder el plan

### Ecosistema

- Cubre EC2 en clústeres ECS, EKS y EMR
- Vale para default, Dedicated y Host

## Desventajas

### Compromiso rígido

- Atado a una familia y una región
- Los términos no cambian tras la compra
- Pagas el compromiso aunque no lo uses

### Cobertura limitada

- Solo EC2: ni Fargate ni Lambda
- Cargo de EKS no cubierto, solo sus EC2
- Cuota Dedicated de $2/h sin descuento

### Alcance

- Instancias u-metal no cubiertas
- Cambiar de familia exige otro plan
- Sin descuento en otras regiones

## Fuentes

AWS Savings Plans User Guide (qué son, tipos de planes) y página oficial Compute and EC2 Instance Savings Plans Pricing, consultados el 28-dic-2026.

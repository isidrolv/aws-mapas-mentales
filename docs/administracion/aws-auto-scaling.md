# AWS Auto Scaling

> Ancla mental: ajusta capacidad cuando cambia la demanda

![Mapa mental de AWS Auto Scaling](../mapas/aws-auto-scaling.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-auto-scaling.html){ .md-button }

## Propiedades

### Grupos de instancias

- Un Auto Scaling group reúne instancias EC2
- Define capacidad mínima, deseada y máxima
- Usa una plantilla para lanzar instancias

### Políticas de escalado

- Puede añadir o quitar capacidad según la demanda
- Admite seguimiento de objetivos y previsiones
- También permite modificar capacidad manualmente

### Salud y equilibrio

- Sustituye instancias que no superan sus controles
- Puede distribuir instancias entre varias zonas
- Registra instancias sanas en el balanceador

### Opciones de compra

- Un grupo puede combinar tipos de instancia
- Puede usar instancias On-Demand y Spot
- Capacity Rebalancing ayuda ante riesgo Spot

## Ventajas

### Elasticidad automática

- Añade capacidad para atender picos de carga
- Reduce capacidad cuando la demanda disminuye

### Mayor disponibilidad

- Reemplaza instancias EC2 deterioradas
- Varias zonas ayudan a resistir un fallo local

### Coste del servicio

- EC2 Auto Scaling no añade tarifa propia
- Se pagan EC2, EBS y otros recursos utilizados

## Desventajas

### Ajuste de políticas

- Los límites deben reflejar la demanda esperada
- Un umbral inadecuado puede escalar tarde

### Estado de aplicación

- La reducción puede terminar instancias activas
- Las cargas con estado necesitan planificar la salida

### Dependencias externas

- El escalado necesita capacidad EC2 disponible
- Las alarmas y recursos asociados generan cargos

## Fuentes

Fuente: Amazon EC2 Auto Scaling User Guide, https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html (29-dic-2026).

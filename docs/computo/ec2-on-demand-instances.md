# EC2 On-Demand Instances

> Ancla mental: pago por segundo, sin compromiso ni interrupciones

![Mapa mental de EC2 On-Demand Instances](../mapas/ec2-on-demand-instances.png)

[Abrir el mapa interactivo (HTML)](../mapas/ec2-on-demand-instances.html){ .md-button }

## Propiedades

### Pago por uso

- Por segundo, con mínimo de 60 s
- Precio fijo por segundo en ejecución
- Sin compromisos a largo plazo

### Control total

- Tú decides arrancar, parar o terminar
- Solo pagas el estado running
- Hibernar y reiniciar bajo tu control

### Facturación

- Por segundos en Linux y Windows
- SLES se cobra por hora completa
- EBS-optimized gratis en generación actual

### Cuotas

- Por vCPU y familia de instancias
- Standard: 5 vCPUs por defecto (ajustable)
- Suben automáticamente con el uso

## Ventajas

### Flexibilidad

- Ideal para cargas cortas e irregulares
- Sin planificar compras ni hardware
- Escala y para cuando quieras

### Disponibilidad

- Para cargas que no pueden interrumpirse
- Capacidad reservable al mismo precio

### Previsibilidad

- Precio conocido y estable por segundo
- Al parar, dejas de pagar el cómputo

## Desventajas

### Precio

- Sin descuento: tarifa base de referencia
- Savings Plans, Spot o RI salen más baratos
- Capacidad reservada sin usar también se paga

### Extras

- Créditos CPU de T unlimited se cobran
- IPs elásticas se cobran, usadas o no
- AMD SEV-SNP suma un 10 % por hora

### Límites

- Las cuotas por vCPU pueden frenar el escalado
- Familias P, G e Inf empiezan con cuota 0
- Reservas cuentan en tu cuota aunque estén libres

## Fuentes

Amazon EC2 User Guide (On-Demand Instances y cuotas) y página oficial Amazon EC2 On-Demand Pricing, consultados el 28-dic-2026.

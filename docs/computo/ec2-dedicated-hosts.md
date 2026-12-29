# EC2 Dedicated Hosts

> Ancla mental: un servidor físico entero, solo para ti

![Mapa mental de EC2 Dedicated Hosts](../mapas/ec2-dedicated-hosts.png)

[Abrir el mapa interactivo (HTML)](../mapas/ec2-dedicated-hosts.html){ .md-button }

## Propiedades

### Hardware

- Servidor físico íntegramente para tu cuenta
- Ves sockets, núcleos y el ID del host
- BYOL: licencias por socket, core o VM

### Colocación

- Afinitad: tus instancias siguen en su host
- 1 tipo de instancia o varios de una familia
- Cada instancia consume núcleos del host

### Facturación

- Por segundo, mínimo 60 s, por host activo
- El precio varía por familia y región
- Se libera cuando quieres para dejar de pagar

### Descuentos

- Reservas: hasta 70 % menos que On-Demand
- Términos de 1 o 3 años, 3 formas de pago
- Savings Plans también cubren estos hosts

### Gestión

- Se puede compartir entre cuentas
- Recuperación automática si el host falla

## Ventajas

### Licencias

- Usa tus licencias de Windows o SQL Server
- Sin recargo por software bajo BYOL

### Cumplimiento

- Aislamiento físico para requisitos normativos
- Rendimiento más predecible sin contendedores

### Control

- Decides qué instancias corren en cada host
- Mueves instancias entre tus hosts

### Coste

- Evitas las licencias incluidas en el precio EC2
- La reserva fija el precio por 1 o 3 años

## Desventajas

### Coste

- Se paga el host completo aunque esté hueco
- Sin Free Tier para Dedicated Hosts

### Restricciones

- No admite instancias de Amazon RDS
- Sin Capacity Reservations sobre el host
- No se lanzan en placement groups

### Comercial

- Con reserva, no lo liberas hasta fin de término
- El descuento cubre familia, no tamaño de instancia

### Cuota

- Cuota inicial de 0 hosts por familia
- Solo cuentan como cuota los hosts en ejecución

## Fuentes

EC2 User Guide (Dedicated Hosts: resumen, facturación, límites y cuotas) y guía de decisión de opciones de compra de EC2 (consultadas el 28-dic-2026).

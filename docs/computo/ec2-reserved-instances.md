# EC2 Reserved Instances

> Ancla mental: un descuento de facturación, no una instancia

![Mapa mental de EC2 Reserved Instances](../mapas/ec2-reserved-instances.png)

[Abrir el mapa interactivo (HTML)](../mapas/ec2-reserved-instances.html){ .md-button }

## Propiedades

### Qué son

- Descuento de facturación, no instancias
- Se aplica a uso On-Demand que coincide
- El descuento es inmediato al comprar

### Atributos

- Tipo de instancia, región, plataforma, tenancy
- Término de 1 o 3 años, sin renovación
- Al expirar, la instancia pasa a pagar On-Demand

### Alcance

- Regional: vale en cualquier AZ de la región
- Zonal: reserva capacidad en una AZ concreta
- El tamaño flexible aplica a Linux/Unix

### Pago

- All Upfront: todo por adelantado
- Partial: parte al inicio, resto con descuento
- No Upfront: exige historial de facturación

### Tipos

- Standard: máximo descuento, no se intercambia
- Convertible: se intercambia por otra distinta
- Solo Standard se vende en el marketplace

## Ventajas

### Ahorro

- Hasta 72 % menos que el precio On-Demand
- Cuanto más pagas por adelantado, más ahorras

### Capacidad

- Zonal: capacidad asegurada en esa AZ
- Zonal te deja pasar la cuota de instancias

### Gestión

- El descuento se aplica solo, sin más pasos
- Standard se puede vender si ya no la usas

### Capas

- Se aplica antes que cualquier Savings Plan
- El marketplace permite comprar RIs ajenas

## Desventajas

### Rigidez

- No se puede cancelar tras la compra
- Cambia tipo, región o SO y deja de aplicar
- El término se paga aunque no uses la instancia

### Alcance

- Regional no reserva capacidad alguna
- No aplica a instancias Spot

### Contexto

- AWS recomienda Savings Plans por su flexibilidad
- Las familias nuevas pueden no soportar RIs

### Cuotas

- 20 RIs nuevas por región al mes por defecto
- Zonal: 20 por AZ al mes y no se pueden colar

## Fuentes

EC2 User Guide (Reserved Instances: resumen, alcance, tipos y cuotas) y guía de decisión de opciones de compra de EC2 (consultadas el 28-dic-2026).

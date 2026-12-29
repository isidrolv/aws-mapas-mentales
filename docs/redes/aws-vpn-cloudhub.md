# AWS VPN CloudHub

> Ancla mental: todas tus sedes hablan a través de una misma VGW

![Mapa mental de AWS VPN CloudHub](../mapas/aws-vpn-cloudhub.png)

[Abrir el mapa interactivo (HTML)](../mapas/aws-vpn-cloudhub.html){ .md-button }

## Propiedades

### Arquitectura

- Modelo hub-and-spoke con una VGW central
- Varios CGWs, uno por sede remota
- Cada CGW usa un ASN BGP único

### Enrutamiento

- Cada sede anuncia su propio prefijo, p. ej. 10.0.0.0/24
- El VGW re-anuncia las rutas a cada peer BGP
- Funciona con o sin una VPC de por medio

### Conexiones

- Cada sede mantiene una Site-to-Site VPN a la VGW
- Enrutamiento dinámico BGP entre las sedes
- Soporta sedes conectadas por Direct Connect

## Ventajas

### Simplicidad

- Reutiliza tus conexiones a internet existentes
- Sin comprar enlaces privados entre sedes
- Cifrado IPsec entre sedes sin equipos extra

### Coste

- Tramo sede a VGW sin cargo de transferencia
- Solo se paga el tramo VGW a destino, a tarifa estándar
- Modelo económico para muchas sedes remotas

### Uso

- Sirve como conectividad primaria o de respaldo
- Un solo hub para todas las oficinas remotas

## Desventajas

### Requisitos

- Sin rangos IP solapados entre sedes
- IPsec y BGP deben terminar en el mismo equipo
- Hasta 100 rutas dinámicas de cada sede al VGW

### Escalabilidad

- 10 conexiones VPN por VGW por defecto
- Más sedes: ampliar cuota o usar TGW
- 50 CGWs por región por defecto

### Rendimiento

- Cada tramo va a 1,25 Gbps máx. por túnel
- Depende de la calidad de internet de cada sede

### Coste

- La salida de VGW a destino se cobra por GB
- 0,05 $/h por cada conexión VPN de la sede

## Fuentes

AWS Site-to-Site VPN User Guide (VPN CloudHub, límites y cuotas) y whitepaper Amazon VPC Connectivity Options (AWS Site-to-Site VPN y VPN CloudHub) (consultadas el 28-dic-2026).
